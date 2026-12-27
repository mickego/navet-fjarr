# Changelog

## 1.8.1
- Fix: **Configure** refused to save ("value must be one of") when a keyboard key or other unlisted button had double click

## 1.8.0
- Keyboard cards: Nordic (Swedish, Norwegian, Danish print) and English
- Keyboard keys get readable names; My buttons takes up to 200 buttons

## 1.7.0
- Choose which cards the dashboard shows for each controller, under **Configure**

## 1.6.0
- New card **My buttons**: test every button, name it, and choose actions
- A blueprint is generated for each controller with exactly your buttons
- Self-named buttons also show on the remote cards

## 1.5.0
- Gamepads: sticks, D-pad and analog triggers are now handled, plus all common buttons
- New blueprint for gamepads (Swedish and English)
- New cards: Xbox-style, PlayStation-style and one-hand controller

## 1.4.3
- Fix: assignments and blue dots were missing on Home Assistant 2026.12

## 1.4.2
- The card explains why no assignments are shown
- The user guide opens inside the card, also in the mobile app

## 1.4.1
- User guide (PDF), opened from **Configure** or from the remote card
- Tests: pin `habluetooth` to the version Home Assistant uses

## 1.4.0
- Three small cards: mini, D-pad and keypad
- Layers: one button can do different things per room, with a layer selector entity and a `layer` blueprint field
- Learn a button: name an unknown button and it appears on the card and in the blueprints

## 1.3.0
- Lovelace card "Navet Fjärr Remote" that reads your blueprint assignments
- Actions `navet_fjarr.press` and `navet_fjarr.start_code`
- Translations: sv, en, de, nb, da, fi. English blueprints

## 1.2.0
- Number, colour, media and channel keys, plus five custom keys

## 1.1.0
- Double click and code entry

## 1.0.0
- First version: pairing from the UI, button events, blueprint and dashboard
