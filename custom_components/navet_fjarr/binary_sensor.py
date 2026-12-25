"""Whether the remote is awake and connected."""

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.const import EntityCategory
from homeassistant.helpers.dispatcher import async_dispatcher_connect

from . import signal
from .entity import NavetEntity


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([Connected(entry, "connected")])


class Connected(NavetEntity, BinarySensorEntity):
    _attr_should_poll = False
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    @property
    def is_on(self):
        return self.entry.runtime_data.connected

    async def async_added_to_hass(self):
        self.async_on_remove(
            async_dispatcher_connect(
                self.hass,
                signal(self.entry.entry_id, "connection"),
                self.async_write_ha_state,
            )
        )
