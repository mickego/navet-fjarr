"""Battery level reported by BlueZ, if the remote provides it."""

from datetime import timedelta
import logging

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.const import PERCENTAGE, EntityCategory

from . import bluez
from .entity import NavetEntity

_LOGGER = logging.getLogger(__name__)
SCAN_INTERVAL = timedelta(minutes=5)


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([Battery(entry, "battery")], update_before_add=True)


class Battery(NavetEntity, SensorEntity):
    _attr_device_class = SensorDeviceClass.BATTERY
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    async def async_update(self):
        try:
            level = await bluez.battery(self.entry.data["address"])
        except bluez.BluezError as err:
            _LOGGER.debug("Battery unavailable: %s", err)
            return
        if level is not None:  # keep last value while the remote sleeps
            self._attr_native_value = level
