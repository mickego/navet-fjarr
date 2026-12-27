"""Turn sticks, hats, analog triggers and mouse movement into button presses."""

from __future__ import annotations

import asyncio
from collections.abc import Callable

EV_REL, EV_ABS = 2, 3
ON, OFF = 0.6, 0.4  # how far a stick is pushed to press, and to release again
MOUSE_STEP = 25  # mouse movement that counts as a push
MOUSE_IDLE = 0.15  # no movement for this long releases it

X, Y, Z, RX, RY, RZ, GAS, BRAKE, HAT_X, HAT_Y = 0, 1, 2, 3, 4, 5, 9, 10, 16, 17
DPAD_X, DPAD_Y = (105, 106), (103, 108)  # same buttons as a remote's arrows
LEFT_X, LEFT_Y = (4098, 4099), (4096, 4097)
RIGHT_X, RIGHT_Y = (4102, 4103), (4100, 4101)
LT, RT = (None, 4104), (None, 4105)


class Axes:
    """One input node. `key` receives (code, 1) on press and (code, 0) on release."""

    def __init__(self, key: Callable[[int, int], None], ranges: dict[int, tuple[int, int]]):
        self._key = key
        self._ranges = ranges
        self._down: dict[int, int] = {}  # axis -> code held
        self._moved = {0: 0, 1: 0}
        self._release: dict[int, asyncio.TimerHandle] = {}
        self.roles = {HAT_X: DPAD_X, HAT_Y: DPAD_Y, X: LEFT_X, Y: LEFT_Y}
        if RX in ranges and RY in ranges:  # PlayStation and xpad style
            self.roles |= {RX: RIGHT_X, RY: RIGHT_Y, Z: LT, RZ: RT}
        else:  # generic Bluetooth gamepads, such as Xbox
            self.roles |= {Z: RIGHT_X, RZ: RIGHT_Y, BRAKE: LT, GAS: RT}

    @property
    def analog_triggers(self) -> bool:
        return any(a in self._ranges and r in (LT, RT) for a, r in self.roles.items())

    def absolute(self, axis: int, value: int) -> None:
        if axis not in self.roles or axis not in self._ranges:
            return
        negative, positive = self.roles[axis]
        low, high = self._ranges[axis]
        if high <= low:
            return
        if negative is None:  # trigger rests at the low end
            position = (value - low) / (high - low)
        else:
            position = (value - (low + high) / 2) / ((high - low) / 2)
        held = self._down.get(axis)
        wanted = positive if position > ON else negative if position < -ON else None
        if held and (position if held == positive else -position) > OFF:
            wanted = held
        self._set(axis, wanted)

    def relative(self, axis: int, value: int) -> None:
        if axis not in self._moved:
            return
        if self._moved[axis] * value < 0:
            self._moved[axis] = 0
        self._moved[axis] += value
        if abs(self._moved[axis]) < MOUSE_STEP:
            return
        pair = LEFT_X if axis == 0 else LEFT_Y
        self._set(100 + axis, pair[self._moved[axis] > 0])
        if timer := self._release.pop(axis, None):
            timer.cancel()
        self._release[axis] = asyncio.get_running_loop().call_later(
            MOUSE_IDLE, self._stop, axis
        )

    def _stop(self, axis: int) -> None:
        self._moved[axis] = 0
        self._release.pop(axis, None)
        self._set(100 + axis, None)

    def _set(self, axis: int, code: int | None) -> None:
        held = self._down.get(axis)
        if held == code:
            return
        if held:
            del self._down[axis]
            self._key(held, 0)
        if code:
            self._down[axis] = code
            self._key(code, 1)

    def close(self) -> None:
        for timer in self._release.values():
            timer.cancel()
        self._release.clear()
