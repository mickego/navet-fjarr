"""Navet Fjärr - Bluetooth TV remotes as Home Assistant buttons."""

from __future__ import annotations

import logging
from pathlib import Path

from homeassistant.components.automation.helpers import async_get_blueprints
from homeassistant.components.frontend import add_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.loader import async_get_integration

from . import bluez, custom, mapping
from .blueprint_writer import install_blueprints
from .const import (
    BUS_EVENT,
    CONF_BUTTONS,
    CONF_DOUBLE,
    CONF_LAYERS,
    CONF_LEARNED,
    DEFAULT_DOUBLE,
    DOMAIN,
)
from .remote import RemoteListener

_LOGGER = logging.getLogger(__name__)
PLATFORMS = [
    Platform.BINARY_SENSOR,
    Platform.EVENT,
    Platform.SELECT,
    Platform.SENSOR,
]
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)
HERE = Path(__file__).parent


def signal(entry_id: str, kind: str) -> str:
    return f"{DOMAIN}_{entry_id}_{kind}"


async def write_blueprints(hass: HomeAssistant) -> None:
    """(Re)write the blueprints, including fields for learned buttons."""
    learned: dict[str, str] = {}
    for entry in hass.config_entries.async_entries(DOMAIN):
        learned.update(entry.options.get(CONF_LEARNED, {}))
    own = {
        custom.blueprint_name(entry.data["address"]): custom.blueprint(
            entry.data["name"],
            hass.config.language,
            entry.options[CONF_BUTTONS],
            set(entry.options.get(CONF_DOUBLE, DEFAULT_DOUBLE)),
        )
        for entry in hass.config_entries.async_entries(DOMAIN)
        if entry.options.get(CONF_BUTTONS)
    }
    target = Path(hass.config.path("blueprints/automation/navet_fjarr"))
    await hass.async_add_executor_job(
        install_blueprints, HERE / "blueprints", target, learned, own
    )
    await async_get_blueprints(hass).async_reset_cache()


async def async_setup(hass: HomeAssistant, config) -> bool:
    await write_blueprints(hass)

    version = (await async_get_integration(hass, DOMAIN)).version
    await hass.http.async_register_static_paths(
        [StaticPathConfig("/navet_fjarr_static", str(HERE / "frontend"), False)]
    )
    for script in ("card.js", "strategy.js"):
        add_extra_js_url(hass, f"/navet_fjarr_static/{script}?v={version}")
    mapping.async_register(hass)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    address, name = entry.data["address"], entry.data["name"]
    await write_blueprints(hass)
    device = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(DOMAIN, address)},
        connections={(dr.CONNECTION_BLUETOOTH, address)},
        name=name,
        manufacturer="Google TV / Bluetooth",
    )

    @callback
    def on_press(button: str, press: str, code: int) -> None:
        hass.bus.async_fire(
            BUS_EVENT,
            {
                "device_id": device.id,
                "address": address,
                "name": name,
                "button": button,
                "press": press,
                "key_code": code,
                "layer": entry.runtime_data.layer,
            },
        )
        async_dispatcher_send(hass, signal(entry.entry_id, "press"), button, press, code)

    @callback
    def on_connection() -> None:
        async_dispatcher_send(hass, signal(entry.entry_id, "connection"))

    @callback
    def on_code(event: str, code: str) -> None:
        async_dispatcher_send(hass, signal(entry.entry_id, "code"), event, code)

    entry.runtime_data = listener = RemoteListener(
        hass,
        address,
        name,
        on_press,
        on_connection,
        on_code,
        set(entry.options.get(CONF_DOUBLE, DEFAULT_DOUBLE)),
        {int(code): label for code, label in entry.options.get(CONF_LEARNED, {}).items()},
    )
    layers = entry.options.get(CONF_LAYERS, [])
    listener.layer = layers[0] if layers else ""
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_create_background_task(hass, listener.run(), f"{DOMAIN} {address}")
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def async_remove_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Removing the integration also removes the Bluetooth pairing."""
    try:
        await bluez.forget(entry.data["address"])
    except Exception:  # noqa: BLE001 - removal must never fail
        _LOGGER.warning("Could not unpair %s", entry.data["address"], exc_info=True)
