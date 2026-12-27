"""Find, pair and add a remote entirely from the Home Assistant UI."""

from __future__ import annotations

import asyncio

from homeassistant.config_entries import ConfigFlow, OptionsFlowWithReload
from homeassistant.core import callback
from homeassistant.helpers import selector
import voluptuous as vol

from . import bluez
from .const import (
    BUTTONS,
    CARDS,
    CONF_BUTTONS,
    CONF_CARDS,
    CONF_DOUBLE,
    CONF_LAYERS,
    CONF_LEARNED,
    DEFAULT_DOUBLE,
    DOMAIN,
)
from .remote import find_devices

INPUT_WAIT = 15


class NavetFjarrFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    def __init__(self) -> None:
        self._remotes: dict[str, bluez.Remote] = {}

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return OptionsFlow()

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            try:
                found = await bluez.scan()
            except bluez.BluezError as err:
                errors["base"] = err.key
            else:
                configured = self._async_current_ids()
                self._remotes = {
                    r.address: r for r in found if r.address not in configured
                }
                if self._remotes:
                    return await self.async_step_pick()
                errors["base"] = "nothing_found"
        return self.async_show_form(
            step_id="user", data_schema=vol.Schema({}), errors=errors
        )

    async def async_step_pick(self, user_input=None):
        errors = {}
        if user_input is not None:
            remote = self._remotes[user_input["address"]]
            await self.async_set_unique_id(remote.address)
            self._abort_if_unique_id_configured()
            try:
                await bluez.pair(remote, user_input.get("reset", False))
                remote.paired = True
                await self._wait_for_input(remote)
            except bluez.BluezError as err:
                errors["base"] = err.key
            else:
                return self.async_create_entry(
                    title=remote.name,
                    data={"address": remote.address, "name": remote.name},
                )
        choices = {
            a: f"{r.name} ({a}){' ✓' if r.paired else ''}"
            for a, r in self._remotes.items()
        }
        return self.async_show_form(
            step_id="pick",
            data_schema=vol.Schema(
                {
                    vol.Required("address"): vol.In(choices),
                    vol.Optional("reset", default=False): bool,
                }
            ),
            errors=errors,
        )

    async def _wait_for_input(self, remote: bluez.Remote) -> None:
        for _ in range(INPUT_WAIT):
            devices = await self.hass.async_add_executor_job(
                find_devices, remote.address, remote.name
            )
            if devices:
                for device in devices:
                    device.close()
                return
            await asyncio.sleep(1)
        raise bluez.BluezError("no_input")


class OptionsFlow(OptionsFlowWithReload):
    """Double click and layers, and teaching the remote unknown buttons."""

    _code: int | None = None

    async def async_step_init(self, user_input=None):
        return self.async_show_menu(step_id="init", menu_options=["settings", "learn", "guide"])

    async def async_step_guide(self, user_input=None):
        if user_input is not None:
            return await self.async_step_init()
        link = '<a href="/navet_fjarr_static/guide/index.html" target="_blank">📖 Navet Fjärr user guide</a>'
        return self.async_show_form(
            step_id="guide", data_schema=vol.Schema({}), description_placeholders={"link": link}
        )

    async def async_step_settings(self, user_input=None):
        options = dict(self.config_entry.options)
        learned = options.get(CONF_LEARNED, {})
        if user_input is not None:
            forget = user_input.pop("forget", [])
            names = [n.strip() for n in user_input.get(CONF_LAYERS, []) if n.strip()]
            options |= user_input
            options[CONF_LAYERS] = list(dict.fromkeys(names))
            options[CONF_LEARNED] = {c: n for c, n in learned.items() if c not in forget}
            return self.async_create_entry(data=options)
        # every value already chosen must be in the list, or the form is refused:
        # keyboard keys and other unknown buttons are not among the fixed ones
        labels = {b: b for b in BUTTONS}
        labels |= {f"learn_{c}": n for c, n in learned.items()}
        for button in options.get(CONF_DOUBLE, DEFAULT_DOUBLE):
            labels.setdefault(button, button)
        labels |= {b["id"]: b["name"] for b in options.get(CONF_BUTTONS, [])}
        buttons = [{"value": value, "label": label} for value, label in labels.items()]
        schema = {
            vol.Optional(
                CONF_DOUBLE, default=options.get(CONF_DOUBLE, DEFAULT_DOUBLE)
            ): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=buttons, multiple=True, translation_key="button",
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
            vol.Optional(
                CONF_LAYERS, description={"suggested_value": options.get(CONF_LAYERS, [])}
            ): selector.TextSelector(selector.TextSelectorConfig(multiple=True)),
        }
        schema[
            vol.Optional(CONF_CARDS, default=options.get(CONF_CARDS, ["remote"]))
        ] = selector.SelectSelector(
            selector.SelectSelectorConfig(
                options=CARDS, multiple=True, translation_key="card",
                mode=selector.SelectSelectorMode.LIST,
            )
        )
        if learned:
            schema[vol.Optional("forget", default=[])] = selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=[{"value": c, "label": n} for c, n in learned.items()],
                    multiple=True,
                )
            )
        return self.async_show_form(step_id="settings", data_schema=vol.Schema(schema))

    async def async_step_learn(self, user_input=None):
        listener = getattr(self.config_entry, "runtime_data", None)
        errors = {}
        if listener is None:
            return self.async_abort(reason="not_loaded")
        if user_input is None:
            listener.last_unknown = None
        elif listener.last_unknown is None:
            errors["base"] = "nothing_pressed"
        else:
            self._code = listener.last_unknown
            return await self.async_step_name()
        return self.async_show_form(
            step_id="learn", data_schema=vol.Schema({}), errors=errors
        )

    async def async_step_name(self, user_input=None):
        if user_input is not None and (name := user_input["name"].strip()):
            options = dict(self.config_entry.options)
            options[CONF_LEARNED] = {
                **options.get(CONF_LEARNED, {}), str(self._code): name[:30]
            }
            return self.async_create_entry(data=options)
        return self.async_show_form(
            step_id="name",
            data_schema=vol.Schema({vol.Required("name"): str}),
            description_placeholders={"code": str(self._code)},
        )
