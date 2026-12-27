"""Your own buttons: test them, name them and get a blueprint with exactly those."""

from __future__ import annotations

import json
import re

PREFIX = "custom_"
BUTTON_ID = re.compile(r"^[a-z0-9_]{1,32}$")

TEXT = {
    "sv": {
        "title": "Mina knappar", "remote": "Fjärrkontroll", "layer": "Läge (valfritt)",
        "description": "Knapparna du har testat och döpt. Välj en åtgärd för dem du vill använda. "
        "Filen skapas av Navet Fjärr, ändra den inte för hand.",
        "short": "kort tryck", "double": "dubbelklick", "long": "lång tryckning",
        "repeat": "upprepas medan knappen hålls in",
    },
    "en": {
        "title": "My buttons", "remote": "Remote", "layer": "Layer (optional)",
        "description": "The buttons you tested and named. Choose an action for the ones you want. "
        "Navet Fjärr creates this file, do not edit it by hand.",
        "short": "short press", "double": "double click", "long": "long press",
        "repeat": "repeats while held",
    },
}


def blueprint_name(address: str) -> str:
    return f"{PREFIX}{address.replace(':', '').lower()}.yaml"


def blueprint(name: str, language: str, buttons: list[dict], double: set[str]) -> str:
    """The blueprint as YAML text. JSON strings are valid YAML, so names are safe."""
    t = TEXT["sv" if language.startswith("sv") else "en"]
    q = lambda value: json.dumps(value, ensure_ascii=False)  # noqa: E731
    lines = [
        "blueprint:",
        f"  name: {q(f'Navet Fjärr – {t['title']} ({name})')}",
        f"  description: {q(t['description'])}",
        "  domain: automation",
        "  input:",
        "    remote:",
        f"      name: {q(t['remote'])}",
        "      selector:",
        "        entity:",
        "          filter:",
        "            - integration: navet_fjarr",
        "              domain: event",
        "    layer:",
        f"      name: {q(t['layer'])}",
        '      default: ""',
        "      selector:",
        "        text:",
    ]
    branches = []
    for button in buttons:
        key, label = button["id"], button["name"]
        lines += [f"    section_{key}:", f"      name: {q(label)}",
                  "      collapsed: true", "      input:"]
        for press in ("short", "double", "long", "repeat"):
            if press == "double" and key not in double:
                continue
            lines += [f"        {key}_{press}:",
                      f"          name: {q(f'{label} – {t[press]}')}",
                      "          default: []", "          selector:",
                      "            action: {}"]
            branches += ["      - conditions:",
                         f"          - \"{{{{ pressed == '{key}_{press}' }}}}\"",
                         f"        sequence: !input {key}_{press}"]
    lines += [
        "", "mode: queued", "max: 10", "",
        "triggers:", "  - trigger: state", "    entity_id: !input remote", "",
        "conditions:", "  - condition: template", "    value_template: >-",
        "      {{ trigger.from_state is not none and trigger.from_state.state != 'unavailable'",
        "         and trigger.to_state.state not in ['unknown', 'unavailable']",
        "         and trigger.from_state.state != trigger.to_state.state",
        "         and (not (layer | string | trim)",
        "              or trigger.to_state.attributes.layer | default('') | lower",
        "                 == layer | string | trim | lower) }}",
        "", "variables:", "  layer: !input layer",
        '  pressed: "{{ trigger.to_state.attributes.event_type }}"',
        "", "actions:", "  - choose:", *branches,
    ]
    return "\n".join(lines) + "\n"
