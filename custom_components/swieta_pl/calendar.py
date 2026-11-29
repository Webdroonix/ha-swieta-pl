from __future__ import annotations

from datetime import datetime, timedelta

from homeassistant.components.calendar import CalendarEntity, CalendarEvent
from homeassistant.util import dt as dt_util

from .entity import DzienEntity
from .swieta import swieta_roku


async def async_setup_entry(hass, entry, add):
    add([Kalendarz(entry)])


def _ev(s) -> CalendarEvent:
    return CalendarEvent(start=s.data, end=s.data + timedelta(days=1), summary=("🇵🇱 " if s.wolne else "") + s.nazwa,
                         description=(("Dzień wolny od pracy. " if s.wolne else "") + s.opis).strip(),
                         uid=f"{s.data.isoformat()}-swieta-pl")


class Kalendarz(DzienEntity, CalendarEntity):
    _attr_icon = "mdi:calendar-month"

    def __init__(self, entry):
        super().__init__(entry, "kalendarz", "Kalendarz")

    @property
    def event(self):
        today = dt_util.now().date()
        for y in (today.year, today.year + 1):
            for s in swieta_roku(y):
                if s.data >= today:
                    return _ev(s)
        return None

    async def async_get_events(self, hass, start_date: datetime, end_date: datetime):
        out = []
        for y in range(start_date.year, end_date.year + 1):
            for s in swieta_roku(y):
                if start_date.date() <= s.data < end_date.date() + timedelta(days=1):
                    out.append(_ev(s))
        return out
