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
CONF_BUTTONS = "buttons"  # [{"id", "name"}] tested on the card
RECORD_TIMEOUT = 300  # a forgotten test mode ends by itself
CONF_CARDS = "cards"  # cards shown on the Navet Fjärr dashboard
CARDS = ["remote", "buttons", "xbox", "playstation", "onehand", "dpad", "keypad", "mini", "keyboard", "keyboard-en"]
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
    **{f"pad_{n}": n for n in ("a", "b", "c", "x", "y", "z", "lb", "rb", "lt", "rt", "guide", "l3", "r3")},
    **{f"{s}stick_{en}": f"{s}s-{sv}" for s in "lr" for en, sv in
       (("up", "upp"), ("down", "ner"), ("left", "vänster"), ("right", "höger"))},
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
    # gamepads. 307 is X on an Xbox pad and triangle on a PlayStation pad
    304: "pad_a", 305: "pad_b", 306: "pad_c", 309: "pad_z", 307: "pad_x", 308: "pad_y",
    310: "pad_lb", 311: "pad_rb", 312: "pad_lt", 313: "pad_rt",
    314: "pad_select", 315: "pad_start", 316: "pad_guide",
    317: "pad_l3", 318: "pad_r3",
    272: "pad_a", 273: "pad_b",  # one-hand controllers in mouse mode
    # sticks and analog triggers have no key codes of their own
    **{4096 + i: f"lstick_{d}" for i, d in enumerate(("up", "down", "left", "right"))},
    **{4100 + i: f"rstick_{d}" for i, d in enumerate(("up", "down", "left", "right"))},
    4104: "pad_lt", 4105: "pad_rt",
}
BUTTONS = list(dict.fromkeys(KEYS.values()))
PRESSES = ("short", "double", "long", "repeat")
CODE_EVENTS = ("code_started", "code_typing", "code_entered", "code_cancelled")
