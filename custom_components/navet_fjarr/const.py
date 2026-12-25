"""Constants for Navet Fjärr."""

DOMAIN = "navet_fjarr"
BUS_EVENT = "navet_fjarr_button"

LONG_PRESS = 0.6  # seconds held before a press counts as long
REPEAT_EVERY = 0.4  # seconds between repeats while still held
MAX_REPEATS = 25  # safety stop if a release is ever lost
DOUBLE_WINDOW = 0.35  # max gap between the two clicks of a double click
CODE_TIMEOUT = 10  # seconds without a press before code entry is cancelled
CONF_DOUBLE = "double_buttons"
CONF_LAYERS = "layers"
CONF_LEARNED = "learned"  # {key code as str: name given by the user}
DEFAULT_DOUBLE = ["ok", "home"]

# Words used in the entered code
CODE_WORDS = {
    "up": "upp", "down": "ner", "left": "vänster", "right": "höger",
    "home": "hem", "youtube": "youtube", "netflix": "netflix",
    "input": "ingång", "power": "av/på", "assistant": "assistent",
    "volume_up": "volym+", "volume_down": "volym-", "mute": "tyst",
    "red": "röd", "green": "grön", "yellow": "gul", "blue": "blå",
    **{f"digit_{i}": str(i) for i in range(10)},
}

# Linux evdev key code -> button name
KEYS = {
    103: "up", 108: "down", 105: "left", 106: "right",
    353: "ok", 28: "ok",
    158: "back", 1: "back",
    172: "home", 102: "home",
    115: "volume_up", 114: "volume_down", 113: "mute",
    588: "youtube", 589: "netflix",
    377: "input", 116: "power",
    217: "assistant", 582: "assistant", 583: "assistant",
    402: "channel_up", 403: "channel_down",
    # digits: top row (KEY_1 is code 2), keypad and remote "numeric" codes
    **{2 + i: f"digit_{(i + 1) % 10}" for i in range(10)},
    **{512 + i: f"digit_{i}" for i in range(10)},
    **{code: f"digit_{n}" for n, code in enumerate((82, 79, 80, 81, 75, 76, 77, 71, 72, 73))},
    96: "ok",
    398: "red", 399: "green", 400: "yellow", 401: "blue",
    164: "play_pause", 207: "play", 128: "stop", 168: "rewind", 208: "forward",
    167: "record", 358: "info", 365: "guide", 139: "menu", 388: "text",
}
BUTTONS = list(dict.fromkeys(KEYS.values()))
PRESSES = ("short", "double", "long", "repeat")
CODE_EVENTS = ("code_started", "code_typing", "code_entered", "code_cancelled")
