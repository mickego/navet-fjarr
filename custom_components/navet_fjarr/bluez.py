"""Scan, pair and query Bluetooth remotes through BlueZ on the system D-Bus."""

from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager, suppress
from dataclasses import dataclass
import logging

from dbus_fast import BusType, DBusError, Message, MessageType, Variant
from dbus_fast.aio import MessageBus
from dbus_fast.service import ServiceInterface, method

_LOGGER = logging.getLogger(__name__)

SERVICE = "org.bluez"
ADAPTER = "org.bluez.Adapter1"
DEVICE = "org.bluez.Device1"
BATTERY = "org.bluez.Battery1"
AGENT_PATH = "/org/navet/fjarr/agent"
HID_UUID = "00001812-0000-1000-8000-00805f9b34fb"
SCAN_SECONDS = 15
PAIR_TIMEOUT = 40


class BluezError(Exception):
    """A BlueZ operation failed. `key` is a translation key."""

    def __init__(self, key: str, detail: str = "") -> None:
        super().__init__(detail or key)
        self.key = key


@dataclass
class Remote:
    path: str
    adapter: str
    address: str
    name: str
    paired: bool


class Agent(ServiceInterface):
    """Temporary "just works" pairing agent that accepts one device only."""

    def __init__(self, device_path: str) -> None:
        super().__init__("org.bluez.Agent1")
        self.device_path = device_path

    def _check(self, device: str) -> None:
        if device != self.device_path:
            raise DBusError("org.bluez.Error.Rejected", "Unexpected device")

    @method()
    def Release(self):
        pass

    @method()
    def Cancel(self):
        pass

    @method()
    def RequestConfirmation(self, device: "o", passkey: "u"):
        self._check(device)

    @method()
    def RequestAuthorization(self, device: "o"):
        self._check(device)

    @method()
    def AuthorizeService(self, device: "o", uuid: "s"):
        self._check(device)


async def _call(bus, path, interface, member, signature="", body=None):
    reply = await bus.call(
        Message(
            destination=SERVICE,
            path=path,
            interface=interface,
            member=member,
            signature=signature,
            body=body or [],
        )
    )
    if reply.message_type == MessageType.ERROR:
        detail = reply.body[0] if reply.body else ""
        raise DBusError(reply.error_name, detail)
    return reply.body


@asynccontextmanager
async def system_bus():
    try:
        bus = await MessageBus(bus_type=BusType.SYSTEM).connect()
    except Exception as err:
        raise BluezError("no_dbus", str(err)) from err
    try:
        yield bus
    finally:
        bus.disconnect()


async def _objects(bus) -> dict:
    try:
        body = await _call(
            bus, "/", "org.freedesktop.DBus.ObjectManager", "GetManagedObjects"
        )
    except DBusError as err:
        raise BluezError("no_dbus", str(err)) from err
    return body[0]


def _value(props: dict, key: str, default=None):
    item = props.get(key)
    return default if item is None else item.value


def looks_like_remote(props: dict) -> bool:
    uuids = [u.lower() for u in _value(props, "UUIDs", [])]
    appearance = _value(props, "Appearance", 0)
    name = str(_value(props, "Name", "")).lower()
    return (
        HID_UUID in uuids
        or 0x03C0 <= appearance <= 0x03FF
        or str(_value(props, "Icon", "")).startswith("input-")
        or any(word in name for word in ("remote", "chromecast", "google"))
    )


def parse_remotes(objects: dict) -> list[Remote]:
    """Return remotes that are visible now or already paired."""
    found = []
    for path, interfaces in objects.items():
        props = interfaces.get(DEVICE)
        if props is None or not looks_like_remote(props):
            continue
        paired = bool(_value(props, "Paired", False))
        if not paired and "RSSI" not in props:
            continue
        address = _value(props, "Address", "")
        found.append(
            Remote(
                path=path,
                adapter=_value(props, "Adapter", ""),
                address=address,
                name=_value(props, "Name") or _value(props, "Alias") or address,
                paired=paired,
            )
        )
    return found


async def scan(seconds: float = SCAN_SECONDS) -> list[Remote]:
    async with system_bus() as bus:
        adapters = [p for p, i in (await _objects(bus)).items() if ADAPTER in i]
        if not adapters:
            raise BluezError("no_adapter")
        started = []
        for adapter in adapters:
            try:
                await _call(
                    bus, adapter, "org.freedesktop.DBus.Properties", "Set",
                    "ssv", [ADAPTER, "Powered", Variant("b", True)],
                )
                await _call(bus, adapter, ADAPTER, "StartDiscovery")
                started.append(adapter)
            except DBusError as err:
                _LOGGER.warning("Could not scan on %s: %s", adapter, err)
        if not started:
            raise BluezError("no_adapter")
        try:
            await asyncio.sleep(seconds)
            return parse_remotes(await _objects(bus))
        finally:
            for adapter in started:
                with suppress(DBusError):
                    await _call(bus, adapter, ADAPTER, "StopDiscovery")


async def pair(remote: Remote, reset: bool = False) -> None:
    """Pair, trust and connect. `reset` drops an old bond first."""
    async with system_bus() as bus:
        agent = Agent(remote.path)
        bus.export(AGENT_PATH, agent)
        manager = "org.bluez.AgentManager1"
        discovering = False
        registered = False
        try:
            await _call(
                bus, "/org/bluez", manager, "RegisterAgent",
                "os", [AGENT_PATH, "NoInputNoOutput"],
            )
            registered = True
            await _call(
                bus, "/org/bluez", manager, "RequestDefaultAgent", "o", [AGENT_PATH]
            )
            with suppress(DBusError):
                await _call(bus, remote.adapter, ADAPTER, "StartDiscovery")
                discovering = True

            paired = remote.paired
            if paired and reset:
                await _call(
                    bus, remote.adapter, ADAPTER, "RemoveDevice", "o", [remote.path]
                )
                paired = False
                async with asyncio.timeout(PAIR_TIMEOUT):
                    while remote.path not in await _objects(bus):
                        await asyncio.sleep(1)

            if not paired:
                async with asyncio.timeout(PAIR_TIMEOUT):
                    await _call(bus, remote.path, DEVICE, "Pair")

            await _call(
                bus, remote.path, "org.freedesktop.DBus.Properties", "Set",
                "ssv", [DEVICE, "Trusted", Variant("b", True)],
            )
            try:
                async with asyncio.timeout(PAIR_TIMEOUT):
                    await _call(bus, remote.path, DEVICE, "Connect")
            except DBusError as err:
                if not err.type.endswith(("AlreadyConnected", "InProgress")):
                    raise
        except TimeoutError as err:
            raise BluezError("pair_timeout") from err
        except DBusError as err:
            _LOGGER.warning("Pairing %s failed: %s %s", remote.address, err.type, err)
            raise BluezError("pair_failed", str(err)) from err
        finally:
            if discovering:
                with suppress(DBusError):
                    await _call(bus, remote.adapter, ADAPTER, "StopDiscovery")
            if registered:
                with suppress(DBusError):
                    await _call(
                        bus, "/org/bluez", manager, "UnregisterAgent",
                        "o", [AGENT_PATH],
                    )


def _find(objects: dict, address: str):
    for path, interfaces in objects.items():
        props = interfaces.get(DEVICE)
        if props and str(_value(props, "Address", "")).upper() == address.upper():
            yield path, interfaces


async def battery(address: str) -> int | None:
    async with system_bus() as bus:
        for _, interfaces in _find(await _objects(bus), address):
            if BATTERY in interfaces:
                return _value(interfaces[BATTERY], "Percentage")
    return None


async def forget(address: str) -> None:
    async with system_bus() as bus:
        for path, interfaces in _find(await _objects(bus), address):
            adapter = _value(interfaces[DEVICE], "Adapter")
            await _call(bus, adapter, ADAPTER, "RemoveDevice", "o", [path])
