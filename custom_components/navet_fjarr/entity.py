"""Shared entity base."""

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import Entity

from .const import DOMAIN


class NavetEntity(Entity):
    _attr_has_entity_name = True

    def __init__(self, entry, key: str) -> None:
        self.entry = entry
        address = entry.data["address"]
        self._attr_translation_key = key
        self._attr_unique_id = f"{address}_{key}"
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN, address)})
