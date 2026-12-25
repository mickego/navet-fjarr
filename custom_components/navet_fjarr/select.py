"""The active layer: which set of automations the remote controls."""

from homeassistant.components.select import SelectEntity
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.restore_state import RestoreEntity

from .const import CONF_LAYERS, DOMAIN
from .entity import NavetEntity


async def async_setup_entry(hass, entry, async_add_entities):
    layers = entry.options.get(CONF_LAYERS, [])
    if layers:
        async_add_entities([Layer(entry, "layer", layers)])
        return
    registry = er.async_get(hass)
    unique_id = f"{entry.data['address']}_layer"
    if entity_id := registry.async_get_entity_id("select", DOMAIN, unique_id):
        registry.async_remove(entity_id)


class Layer(NavetEntity, SelectEntity, RestoreEntity):
    _attr_should_poll = False
    _attr_icon = "mdi:layers"

    def __init__(self, entry, key, layers):
        super().__init__(entry, key)
        self._attr_options = list(layers)
        self._attr_current_option = layers[0]

    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        last = await self.async_get_last_state()
        if last and last.state in self.options:
            self._attr_current_option = last.state
        self.entry.runtime_data.layer = self._attr_current_option

    async def async_select_option(self, option: str) -> None:
        self.entry.runtime_data.layer = option
        self._attr_current_option = option
        self.async_write_ha_state()
