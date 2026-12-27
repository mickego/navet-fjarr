"""Copy the bundled blueprints and add a section for every learned button."""

from __future__ import annotations

import json
from pathlib import Path

PRESS = {
    "sv": (("short", "kort tryck"), ("double", "dubbelklick"), ("long", "lång tryckning")),
    "en": (("short", "short press"), ("double", "double click"), ("long", "long press")),
}
LANGUAGE = {"knappar.yaml": "sv", "buttons_en.yaml": "en",
            "gamepad.yaml": "sv", "gamepad_en.yaml": "en"}


def add_learned(text: str, language: str, learned: dict[str, str]) -> str:
    inputs, branches = [], []
    for code, name in sorted(learned.items(), key=lambda item: int(item[0])):
        key = f"learn_{int(code)}"
        inputs += [f"    section_{key}:", f"      name: {json.dumps(name)}",
                   "      collapsed: true", "      input:"]
        for press, label in PRESS[language]:
            inputs += [f"        {key}_{press}:",
                       f"          name: {json.dumps(f'{name} - {label}')}",
                       "          default: []", "          selector:",
                       "            action: {}"]
            branches += ["      - conditions:",
                         f"          - \"{{{{ pressed == '{key}_{press}' }}}}\"",
                         f"        sequence: !input {key}_{press}"]
    if not inputs:
        return text
    head, tail = text.split("\nmode: queued", 1)
    text = head.rstrip() + "\n" + "\n".join(inputs) + "\n\nmode: queued" + tail
    # new branches go first under "choose", with the same indentation as the others
    start = text.index("- choose:\n") + len("- choose:\n")
    indent = len(text[start:]) - len(text[start:].lstrip(" "))
    block = "".join(" " * indent + line[6:] + "\n" for line in branches)
    return text[:start] + block + text[start:]


def install_blueprints(
    source: Path, target: Path, learned: dict[str, str], own: dict[str, str] | None = None
) -> None:
    target.mkdir(parents=True, exist_ok=True)
    for name, text in (own or {}).items():
        (target / name).write_text(text, encoding="utf-8")
    for path in source.glob("*.yaml"):
        text = path.read_text(encoding="utf-8")
        if path.name in LANGUAGE:
            text = add_learned(text, LANGUAGE[path.name], learned)
        (target / path.name).write_text(text, encoding="utf-8")
