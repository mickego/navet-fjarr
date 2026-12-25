"""One event entity per remote; every press is an event type."""

from homeassistant.components.event import EventEntity
from homeassistant.core import callback
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity_platform import async_get_current_platform
import voluptuous as vol

from . import signal
from .const import BUTTONS, CODE_EVENTS, CODE_TIMEOUT, PRESSES
from .entity import NavetEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_get_current_platform().async_register_entity_service(
        "start_code",
        {
            vol.Optional("timeout", default=CODE_TIMEOUT): vol.All(
                vol.Coerce(float), vol.Range(min=2, max=60)
            )
        },
        "async_start_code",
    )
    async_get_current_platform().async_register_entity_service(
        "press",
        {
            vol.Required("button"): vol.Match(r"^[a-z0-9_]{1,32}$"),
            vol.Optional("press", default="short"): vol.In(PRESSES),
        },
        "async_press",
    )
    async_add_entities([ButtonEvent(entry, "button")])


class ButtonEvent(NavetEntity, EventEntity):
    """Always available, so a sleeping remote never re-triggers automations."""

    _attr_should_poll = False

    def __init__(self, entry, key):
        super().__init__(entry, key)
        self._attr_event_types = [
            *(f"{b}_{p}" for b in BUTTONS for p in PRESSES),
            *CODE_EVENTS,
        ]

    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        self.async_on_remove(
            async_dispatcher_connect(
                self.hass, signal(self.entry.entry_id, "code"), self._code
            )
        )
        self.async_on_remove(
            async_dispatcher_connect(
                self.hass, signal(self.entry.entry_id, "press"), self._press
            )
        )

    @callback
    def _press(self, button: str, press: str, code: int) -> None:
        event_type = f"{button}_{press}"
        if event_type not in self._attr_event_types:
            self._attr_event_types = [*self._attr_event_types, event_type]
        self._trigger_event(
            event_type,
            {"button": button, "key_code": code, "layer": self.entry.runtime_data.layer},
        )
        self.async_write_ha_state()

    async def async_press(self, button: str, press: str) -> None:
        self.entry.runtime_data.virtual_press(button, press)

    async def async_start_code(self, timeout: float) -> None:
        self.entry.runtime_data.code.start(timeout)

    @callback
    def _code(self, event: str, code: str) -> None:
        buttons = list(self.entry.runtime_data.code.buttons)
        data = {"count": len(buttons)}
        if event != "code_typing":  # never publish a half typed code
            data |= {"code": code, "buttons": buttons}
        self._trigger_event(event, data)
        self.async_write_ha_state()
