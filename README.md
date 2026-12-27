# Navet Fjärr

Use a Google TV (Bluetooth) remote to control anything in Home Assistant.
Pairing is done in the UI: no terminal and no `configuration.yaml`.

![The remote card, dark and light](docs/card.png)

*Preview rendered with test data.*

**[User guide (PDF)](custom_components/navet_fjarr/frontend/guide.pdf)**

## Features
- Scan, pair and add the remote from **Add integration**
- Short press, double click, long press and hold-to-repeat
- Code entry: type a button series and confirm with OK
- Blueprints for button actions and button codes (English and Swedish)
- Remote card for any dashboard, showing what each button does
- Dashboard strategy, connection and battery sensors
- UI languages: English, Swedish, German, Norwegian, Danish, Finnish

## Requirements
- Home Assistant **2026.10** or newer on Linux (developed for Home Assistant OS)
- A Bluetooth adapter attached to the Home Assistant machine (a USB dongle is fine).
  ESPHome Bluetooth proxies do not work.
- A Bluetooth Low Energy TV remote that Linux accepts as an input device

## Installation
**Marketplace** (Home Assistant 2026.11+; on 2026.10 use HACS)
1. **Settings > Marketplace > Add from link** and paste this repository's URL.
2. Install **Navet Fjärr** and restart Home Assistant.

**Manual:** copy `custom_components/navet_fjarr` to `/config/custom_components/` and restart.

## Setup
1. **Settings > Devices & services > Add integration > Navet Fjärr.**
2. Hold **Back + Home** on the remote until its light blinks, then follow the guide.
3. **Settings > Automations > Blueprints > Navet Remote - buttons > Create automation.**
4. Reload the browser or app, edit a dashboard and add the card **Navet Fjärr Remote**.

## Buttons and gestures
| Gesture | Notes |
|---|---|
| Short press | |
| Double click | On for OK and Home. Choose more under **Configure**. Those buttons react 0.35 s later |
| Long press | Held for 0.6 s |
| Repeat | D-pad and volume, while held |

The blueprint covers the D-pad, OK, Back, Home, Assistant, volume, mute, YouTube, Netflix,
Input, Power, digits, colour keys, media keys, channel keys and five custom keys.
An unknown key shows up as `key_<number>_short`; [learn it](#learn-a-button) or enter that name as a custom key.

## Layers
A layer changes what the buttons do, for example per room.

1. Under **Configure > Settings**, add your layers, e.g. `Living room`, `Bedroom`, `Motorhome`. A layer selector entity is created.
2. Create one buttons automation per layer and type the layer name in its **layer** field. Leave the field empty for buttons that work in every layer.
3. In an automation **without** a layer, give one button the action `select.select_next` on the layer selector.

The cards show the active layer and let you tap to change it. A button assigned both in a layer
automation and in one without a layer runs both.

## Learn a button
1. Press the unknown button on the remote.
2. Open **Configure > Learn a button**, submit, and give it a name.

The button then appears on the card and as three new fields (short, double, long) in both buttons
blueprints. Remove it under **Configure > Settings**. Double click for a learned button is
turned on there as well. If the new fields do not show, reload the browser.

## Gamepads
Pair a Bluetooth gamepad the same way as a remote (put it in pairing mode first). Sticks, D-pad,
triggers and buttons become presses with the same gestures.

- Blueprint: **Navet Remote - gamepad**
- Cards: `custom:navet-fjarr-xbox-card`, `custom:navet-fjarr-playstation-card`, `custom:navet-fjarr-onehand-card`
- A stick counts as pressed when pushed more than about halfway.
- In code entry, **Start** confirms and **Select** deletes.
- Headset controllers such as Meta Quest do not pair as Bluetooth gamepads and will not work.

## My buttons (any controller)

Add the card `custom:navet-fjarr-buttons-card` (administrators only for setup).

1. Tap **Test buttons** and press every button. No actions run while testing.
2. Tap **Done**, name the buttons and tick **Double click** where you want it, then **Save**.
3. Tap **Choose actions**. An automation is created from your own blueprint and opens in the editor. Fill in actions and save.

The blueprint is generated per controller (`navet_fjarr/custom_<address>.yaml`) and updated when you save.
Names also appear on the other remote cards.

## Button codes
1. In the buttons automation, add the action **Start code entry** to a button, e.g. long press Home.
2. Create an automation from **Navet Remote - button code** with a code such as `1234` or `up up left`.
3. While typing, normal button actions are paused. **OK** confirms, **Back** deletes,
   **hold Back** cancels. It times out after 10 seconds.

Codes are stored in plain text in history. Do not use them for locks or alarms.

## Card
| Card type | Shows |
|---|---|
| `custom:navet-fjarr-card` | The full remote |
| `custom:navet-fjarr-mini-card` | One row: connection, battery and last press |
| `custom:navet-fjarr-dpad-card` | D-pad, OK, Back, Home and volume |
| `custom:navet-fjarr-keypad-card` | Keypad for button codes, with a dot per digit |

On the keypad card the first digit starts code entry, **OK** confirms, ⌫ deletes and **Cancel** aborts.

| Option | Default | Description |
|---|---|---|
| `entity` | required | The remote's button event entity |
| `title` | none | Heading |
| `theme` | `dark` | `dark` or `light` |
| `show_numbers` | `false` | Full card only. Start with extra keys open |
| `show_list` | `false` | Full card only. Start with the assignment list open |

A blue dot means the button has a function, a blue ring that the controlled device is on.
Assignments are read from enabled automations that use the buttons blueprint.
**Anyone who can see the card can run the buttons.**

## Keyboards

`custom:navet-fjarr-keyboard-card` (Nordic) and `custom:navet-fjarr-keyboard-en-card` show a Bluetooth keyboard. To assign keys, use **My buttons**: test the keys you want, save and choose actions. The keyboard card shows a blue dot on assigned keys.

## Dashboard

The Navet Fjärr dashboard adds a section per controller. Choose its cards under **Configure > Double click, layers and cards**, then reload the page.

## Actions and events
- `navet_fjarr.press` (`button`, `press`): simulate a press
- `navet_fjarr.start_code` (`timeout`): start code entry
- Bus event `navet_fjarr_button` (`device_id`, `address`, `name`, `button`, `press`, `key_code`)

## Good to know
- A remote bonds to one host only, so it stops controlling your TV.
- Do not also add it to the Keyboard Remote integration.
- The remote sleeps to save power. The first press after a pause may be lost.
- Some Google TV remotes may not reconnect reliably.
- Some models (for example Onn) are rejected by the Linux kernel and will not work.
- Keys programmed for TV infrared may send nothing over Bluetooth.
- Removing the integration entry also removes the Bluetooth pairing.
- The blueprints are overwritten on restart. Do not edit them by hand.

## Troubleshooting
| Problem | Try |
|---|---|
| Nothing found | Enter pairing mode again, keep the remote close, check the adapter |
| Pairing fails | Retry and tick **Remove old pairing** |
| Paired but no input device | Press an arrow key and retry; the model may be unsupported |
| Card not listed | Restart Home Assistant and clear the browser or app cache |

## Development
```bash
pip install -r requirements_test.txt
pytest
```
Tests use a simulated remote and a fake BlueZ service on a private D-Bus; they need `dbus-daemon`.
To release, raise `version` in `manifest.json` and push a matching tag (`v1.3.0`).

## License
MIT. Not affiliated with or endorsed by Google, YouTube or Netflix.
