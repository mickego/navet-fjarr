"""Tell the card what each button does, read from the blueprint automations."""

from __future__ import annotations

import re

from homeassistant.components import websocket_api
from homeassistant.components.automation import DATA_COMPONENT
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import area_registry as ar
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
import voluptuous as vol

from .const import (
    CONF_DOUBLE,
    CONF_LAYERS,
    CONF_LEARNED,
    DEFAULT_DOUBLE,
    DOMAIN,
)

BUTTON_BLUEPRINTS = tuple(
    f"navet_fjarr/{name}.yaml"
    for name in ("knappar", "buttons_en", "gamepad", "gamepad_en")
)
_SLOT = re.compile(r"^(.+)_(short|double|long|repeat)$")


def _list(value) -> list:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def _raw_inputs(automation) -> dict:
    """The automation as written. No public accessor; renamed in HA 2026.12."""
    return (
        getattr(automation, "raw_blueprint_inputs", None)
        or getattr(automation, "_blueprint_inputs", None)
        or {}
    )


def summarize(hass: HomeAssistant, actions) -> list[dict]:
    """Flatten an action list into {service, entities, names} for display."""
    registry = er.async_get(hass)
    found: list[dict] = []

    def entity_id(value) -> str | None:
        if not isinstance(value, str) or "{" in value:
            return None
        return er.async_resolve_entity_id(registry, value)

    def walk(node, alias=None) -> None:
        if isinstance(node, list):
            for item in node:
                walk(item)
            return
        if not isinstance(node, dict):
            return
        alias = node.get("alias") or alias
        service = node.get("action") or node.get("service")
        if not isinstance(service, str):
            service = None
        if service is None and "scene" in node:
            service = "scene.turn_on"
        if service is None and "device_id" in node and "type" in node:
            service = f"{node.get('domain', 'device')}.{node['type']}"
        if service:
            entities, names = [], []
            for source in (node.get("target"), node.get("data"), node):
                if not isinstance(source, dict):
                    continue
                for value in _list(source.get("entity_id")):
                    if (resolved := entity_id(value)) and resolved not in entities:
                        entities.append(resolved)
                for value in _list(source.get("area_id")):
                    if area := ar.async_get(hass).async_get_area(value):
                        names.append(area.name)
                for value in _list(source.get("device_id")):
                    if device := dr.async_get(hass).async_get(value):
                        names.append(device.name_by_user or device.name)
            if "scene" in node and (resolved := entity_id(node["scene"])):
                entities.append(resolved)
            found.append(
                {"service": service, "entities": entities,
                 "names": list(dict.fromkeys(n for n in names if n)), "alias": alias}
            )
            return
        # choose / if / repeat / parallel / sequence
        for value in node.values():
            if isinstance(value, (list, dict)):
                walk(value)

    walk(actions)
    return found


def build_mapping(hass: HomeAssistant, event_entity: str, layer: str = "") -> dict:
    slots: dict[str, list] = {}
    player: list[str] = []
    automations: list[str] = []
    component = hass.data.get(DATA_COMPONENT)
    for automation in component.entities if component else []:
        if automation.referenced_blueprint not in BUTTON_BLUEPRINTS:
            continue
        raw = _raw_inputs(automation)
        inputs = raw.get("use_blueprint", {}).get("input", {})
        if inputs.get("remote") != event_entity:
            continue
        state = hass.states.get(automation.entity_id)
        if state is None or state.state != "on":
            continue
        wanted = str(inputs.get("layer") or "").strip().lower()
        automations.append(automation.entity_id)
        if wanted and wanted != layer.lower():
            continue
        player += [p for p in _list(inputs.get("player")) if p]
        for key, value in inputs.items():
            if custom := re.match(r"^custom_(\d)_action$", key):
                event = str(inputs.get(f"custom_{custom[1]}_event", "")).strip()
                slot = event
            else:
                slot = key if _SLOT.match(key) else ""
            if slot and value and (items := summarize(hass, value)):
                slots.setdefault(slot, []).extend(items)
    if player:  # the blueprint also steps the volume on long press and repeat
        for button, service, presses in (
            ("volume_up", "volume_up", ("short", "long", "repeat")),
            ("volume_down", "volume_down", ("short", "long", "repeat")),
            ("mute", "volume_mute", ("short",)),
        ):
            for press in presses:
                slots.setdefault(f"{button}_{press}", []).append(
                    {"service": f"media_player.{service}", "entities": player,
                     "names": [], "alias": None}
                )
    return {"slots": slots, "automations": automations,
            "checked": diagnose(hass, event_entity, layer)}


def diagnose(hass: HomeAssistant, event_entity: str, layer: str) -> list[dict]:
    """Every automation that concerns a remote, and why it shows or does not."""
    found = []
    component = hass.data.get(DATA_COMPONENT)
    for automation in component.entities if component else []:
        raw = _raw_inputs(automation)
        inputs = raw.get("use_blueprint", {}).get("input", {})
        uses = event_entity in automation.referenced_entities
        if automation.referenced_blueprint not in BUTTON_BLUEPRINTS:
            if not uses or str(automation.referenced_blueprint).startswith("navet_fjarr/"):
                continue
            reason, detail = "other_blueprint", ""
        elif inputs.get("remote") != event_entity:
            reason, detail = "other_remote", str(inputs.get("remote"))
        else:
            state = hass.states.get(automation.entity_id)
            wanted = str(inputs.get("layer") or "").strip()
            filled = [k for k, v in inputs.items() if v and (_SLOT.match(k) or k.endswith("_action"))]
            if state is None or state.state != "on":
                reason, detail = "off", ""
            elif wanted and wanted.lower() != layer.lower():
                reason, detail = "layer", wanted
            elif not filled:
                reason, detail = "no_actions", ""
            elif not any(summarize(hass, inputs[k]) for k in filled):
                reason, detail = "unreadable", ", ".join(filled)
            else:
                reason, detail = "ok", ""
        state = hass.states.get(automation.entity_id)
        name = state.name if state else automation.entity_id
        found.append({"name": name, "reason": reason, "detail": detail})
    return found


@callback
def async_register(hass: HomeAssistant) -> None:
    websocket_api.async_register_command(hass, ws_mapping)


@websocket_api.websocket_command(
    {vol.Required("type"): f"{DOMAIN}/mapping", vol.Required("entity_id"): str}
)
@callback
def ws_mapping(hass, connection, msg) -> None:
    entry_id = er.async_get(hass).async_get(msg["entity_id"])
    entry = (
        hass.config_entries.async_get_entry(entry_id.config_entry_id)
        if entry_id and entry_id.platform == DOMAIN
        else None
    )
    if entry is None:
        connection.send_error(msg["id"], "not_found", "Not a Navet remote")
        return
    listener = getattr(entry, "runtime_data", None)
    layer = listener.layer if listener else ""
    result = build_mapping(hass, msg["entity_id"], layer)
    result["layer"] = layer
    result["layers"] = entry.options.get(CONF_LAYERS, [])
    result["learned"] = {
        f"learn_{code}": name for code, name in entry.options.get(CONF_LEARNED, {}).items()
    }
    result["double"] = list(entry.options.get(CONF_DOUBLE, DEFAULT_DOUBLE))
    connection.send_result(msg["id"], result)
