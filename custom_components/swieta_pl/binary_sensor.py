from __future__ import annotations

from datetime import timedelta

from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.util import dt as dt_util

from .entity import DzienEntity
from .swieta import swieto, wolny


async def async_setup_entry(hass, entry, add):
    add([Wolne(entry, 0), Wolne(entry, 1)])


class Wolne(DzienEntity, BinarySensorEntity):
    def __init__(self, entry, off: int):
        super().__init__(entry, f"wolne_{off}", "Dziś wolne" if off == 0 else "Jutro wolne")
        self.off = off
        self._attr_icon = "mdi:sofa-outline" if off == 0 else "mdi:sleep"

    @property
    def is_on(self):
        return wolny(dt_util.now().date() + timedelta(days=self.off))

    @property
    def extra_state_attributes(self):
        d = dt_util.now().date() + timedelta(days=self.off)
        s = swieto(d)
        powod = s.nazwa if s and s.wolne else ("weekend" if d.weekday() >= 5 else "dzień roboczy")
        return {"powod": powod}
