"""Read key presses from the Linux input nodes that belong to one remote."""

from __future__ import annotations

import asyncio
from collections.abc import Callable
from contextlib import suppress
import logging

from .axes import EV_ABS, EV_REL, Axes
from .const import (
    CODE_TIMEOUT,
    CODE_WORDS,
    DOUBLE_WINDOW,
    KEYS,
    LONG_PRESS,
    MAX_REPEATS,
    RECORD_TIMEOUT,
    REPEAT_EVERY,
)

_LOGGER = logging.getLogger(__name__)

SCAN_EVERY = 0.5
EV_KEY = 1


class PressDetector:
    """Turn key down/up into short, double, long and repeat presses."""

    def __init__(
        self,
        emit: Callable[[str, str, int], None],
        wants_double: Callable[[str], bool] = lambda button: False,
        learned: dict[int, str] | None = None,
    ) -> None:
        self._learned = learned or {}
        self._emit = emit
        self._wants_double = wants_double
        self._held: dict[int, asyncio.Task] = {}
        self._long: set[int] = set()
        self._second: set[int] = set()
        self._pending: dict[int, asyncio.TimerHandle] = {}

    def key(self, code: int, value: int) -> None:
        button = self._button(code)
        if value == 1 and code not in self._held:
            if timer := self._pending.pop(code, None):
                timer.cancel()
                self._second.add(code)
            # another button: send waiting clicks first so the order is kept
            for other in list(self._pending):
                self._flush(other)
            self._held[code] = asyncio.create_task(self._hold(code, button))
        elif value == 0 and (task := self._held.pop(code, None)):
            task.cancel()
            if code in self._long:
                self._long.discard(code)
            elif code in self._second:
                self._second.discard(code)
                self._emit(button, "double", code)
            elif self._wants_double(button):
                self._pending[code] = asyncio.get_running_loop().call_later(
                    DOUBLE_WINDOW, self._flush, code
                )
            else:
                self._emit(button, "short", code)

    def _button(self, code: int) -> str:
        if code in self._learned:
            return f"learn_{code}"
        return KEYS.get(code, f"key_{code}")

    def _flush(self, code: int) -> None:
        if timer := self._pending.pop(code, None):
            timer.cancel()
            self._emit(self._button(code), "short", code)

    async def _hold(self, code: int, button: str) -> None:
        await asyncio.sleep(LONG_PRESS)
        if code in self._second:  # click followed by a long press
            self._second.discard(code)
            self._emit(button, "short", code)
        self._long.add(code)
        self._emit(button, "long", code)
        for _ in range(MAX_REPEATS):
            await asyncio.sleep(REPEAT_EVERY)
            self._emit(button, "repeat", code)

    def reset(self) -> None:
        for task in self._held.values():
            task.cancel()
        for timer in self._pending.values():
            timer.cancel()
        self._held.clear()
        self._pending.clear()
        self._long.clear()
        self._second.clear()


class CodeEntry:
    """Collect presses until OK. Back removes one, long back cancels."""

    def __init__(self, done: Callable[[str, str], None]) -> None:
        self._done = done  # (event, code)
        self._words: list[str] = []
        self.buttons: list[str] = []
        self._timer: asyncio.TimerHandle | None = None
        self._timeout = CODE_TIMEOUT

    @property
    def active(self) -> bool:
        return self._timer is not None

    def start(self, timeout: float = CODE_TIMEOUT) -> None:
        self.stop()
        self._words = []
        self.buttons = []
        self._timeout = timeout
        self._arm()
        self._done("code_started", "")

    def press(self, button: str, press: str) -> None:
        if press == "repeat":
            return
        # gamepads have no OK or Back key: Start confirms, Select deletes
        button = {"pad_start": "ok", "pad_select": "back"}.get(button, button)
        if button == "back" and press == "long":
            self._finish("code_cancelled")
        elif button == "ok":
            self._finish("code_entered" if self._words else "code_cancelled")
        else:
            if button == "back":
                if self._words:
                    self._words.pop()
                    self.buttons.pop()
            else:
                self._words.append(CODE_WORDS.get(button, button))
                self.buttons.append(button)
            self._arm()
            self._done("code_typing", "")

    def _arm(self) -> None:
        self.stop()
        self._timer = asyncio.get_running_loop().call_later(
            self._timeout, self._finish, "code_cancelled"
        )

    def _finish(self, event: str) -> None:
        self.stop()
        code = " ".join(self._words) if event == "code_entered" else ""
        self._words = []
        if event != "code_entered":
            self.buttons = []
        self._done(event, code)

    def stop(self) -> None:
        if self._timer:
            self._timer.cancel()
            self._timer = None


def _is_sensor(device) -> bool:
    """Motion sensors and touchpads of a gamepad would flood us with movements."""
    try:
        keys = device.capabilities()
        return 6 in device.input_props() or (330 in keys.get(EV_KEY, []) and EV_ABS in keys)
    except (AttributeError, OSError):
        return False


def _axis_ranges(device) -> dict[int, tuple[int, int]]:
    try:
        found = device.capabilities(absinfo=True).get(EV_ABS, [])
    except (AttributeError, OSError):
        return {}
    return {code: (info.min, info.max) for code, info in found}


def find_devices(address: str, name: str) -> list:
    """Open every input node of this remote (blocking; run in executor)."""
    import evdev  # noqa: PLC0415 - Linux only

    found = []
    for path in evdev.list_devices():
        try:
            device = evdev.InputDevice(path)
        except OSError:
            continue
        uniq = (device.uniq or "").lower()
        mine = uniq == address.lower() or (not uniq and device.name.startswith(name))
        if mine and not _is_sensor(device):
            found.append(device)
        else:
            device.close()
    return found


class RemoteListener:
    """Keep reading a remote; it disappears from /dev/input when it sleeps."""

    def __init__(
        self, hass, address, name, on_press, on_connection, on_code, double,
        learned: dict[int, str] | None = None,
    ) -> None:
        self.layer = ""
        self.last_unknown: int | None = None
        self.hass = hass
        self.address = address
        self.name = name
        self.connected = False
        self._on_connection = on_connection
        self._on_press = on_press
        self.code = CodeEntry(on_code)
        self.double = set(double)
        self.recorded: list[str] | None = None  # a list while buttons are tested
        self._record_timer: asyncio.TimerHandle | None = None
        self._detector = PressDetector(
            self._press,
            lambda b: self.recorded is None and not self.code.active and b in self.double,
            learned,
        )
        self._readers: dict[str, asyncio.Task] = {}

    def _press(self, button: str, press: str, code: int) -> None:
        if code and button.startswith("key_"):
            self.last_unknown = code
        if self.recorded is not None:
            # testing buttons: note them and run nothing
            if code and button not in self.recorded:
                self.recorded.append(button)
            return
        if not self.code.active:
            self._on_press(button, press, code)
            return
        # While a code is typed the normal button actions must not run.
        # A double click that began before the mode started counts twice.
        for _ in range(2 if press == "double" else 1):
            if self.code.active:
                self.code.press(button, press)

    def start_recording(self) -> None:
        self.stop_recording()
        self.code.stop()
        self.recorded = []
        self._record_timer = asyncio.get_running_loop().call_later(
            RECORD_TIMEOUT, self.stop_recording
        )

    def stop_recording(self) -> list[str]:
        if self._record_timer:
            self._record_timer.cancel()
            self._record_timer = None
        found, self.recorded = self.recorded or [], None
        return found

    def virtual_press(self, button: str, press: str) -> None:
        self._press(button, press, 0)

    async def run(self) -> None:
        try:
            while True:
                if not self._readers:
                    devices = await self.hass.async_add_executor_job(
                        find_devices, self.address, self.name
                    )
                    for device in devices:
                        self._readers[device.path] = asyncio.create_task(
                            self._read(device)
                        )
                    if devices:
                        self._set_connected(True)
                await asyncio.sleep(SCAN_EVERY)
        finally:
            for task in list(self._readers.values()):
                task.cancel()
            await asyncio.gather(*self._readers.values(), return_exceptions=True)
            self._detector.reset()
            self.code.stop()
            self.stop_recording()

    async def _read(self, device) -> None:
        axes = Axes(self._detector.key, _axis_ranges(device))
        try:
            # Grab so the presses do not also reach the host console.
            with suppress(OSError):
                device.grab()
            async for event in device.async_read_loop():
                if event.type == EV_KEY:
                    # an analog trigger also sends a key; count it once
                    if not (axes.analog_triggers and event.code in (312, 313)):
                        self._detector.key(event.code, event.value)
                elif event.type == EV_ABS:
                    axes.absolute(event.code, event.value)
                elif event.type == EV_REL:
                    axes.relative(event.code, event.value)
        except OSError:
            _LOGGER.debug("%s disconnected", self.name)
        finally:
            axes.close()
            self._readers.pop(device.path, None)
            with suppress(OSError):
                device.close()
            if not self._readers:
                self._detector.reset()
                self._set_connected(False)

    def _set_connected(self, connected: bool) -> None:
        if connected != self.connected:
            self.connected = connected
            self._on_connection()
