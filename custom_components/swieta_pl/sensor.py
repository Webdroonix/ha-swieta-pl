from __future__ import annotations

from datetime import timedelta

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.util import dt as dt_util

from .entity import DzienEntity
from .swieta import najblizsze_wolne_swieto, najblizszy_dlugi_weekend, swieto, wielkanoc, wolny

DNI = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]


async def async_setup_entry(hass, entry, add):
    add([Dzis(entry), Jutro(entry), NastepneWolne(entry), DlugiWeekend(entry)])


class Dzis(DzienEntity, SensorEntity):
    _attr_icon = "mdi:calendar-star"

    def __init__(self, entry):
        super().__init__(entry, "dzis", "Dziś")

    @property
    def native_value(self):
        s = swieto(dt_util.now().date())
        return s.nazwa if s else "zwykły dzień"

    @property
    def extra_state_attributes(self):
        d = dt_util.now().date()
        s = swieto(d)
        w = wielkanoc(d.year)
        if w < d:
            w = wielkanoc(d.year + 1)
        return {"wolne": wolny(d), "swieto_ustawowe": bool(s and s.wolne), "opis": s.opis if s else "",
                "dzien_tygodnia": DNI[d.weekday()], "wielkanoc": w.isoformat()}


class Jutro(DzienEntity, SensorEntity):
    _attr_icon = "mdi:calendar-arrow-right"

    def __init__(self, entry):
        super().__init__(entry, "jutro", "Jutro")

    @property
    def native_value(self):
        s = swieto(dt_util.now().date() + timedelta(days=1))
        return s.nazwa if s else "zwykły dzień"

    @property
    def extra_state_attributes(self):
        d = dt_util.now().date() + timedelta(days=1)
        s = swieto(d)
        return {"wolne": wolny(d), "swieto_ustawowe": bool(s and s.wolne), "opis": s.opis if s else "", "dzien_tygodnia": DNI[d.weekday()]}


class NastepneWolne(DzienEntity, SensorEntity):
    _attr_icon = "mdi:calendar-heart"
    _attr_device_class = SensorDeviceClass.DATE

    def __init__(self, entry):
        super().__init__(entry, "nastepne_wolne", "Najbliższe święto wolne od pracy")

    @property
    def native_value(self):
        s = najblizsze_wolne_swieto(dt_util.now().date())
        return s.data if s else None

    @property
    def extra_state_attributes(self):
        today = dt_util.now().date()
        s = najblizsze_wolne_swieto(today)
        return {"nazwa": s.nazwa, "za_dni": (s.data - today).days, "dzien_tygodnia": DNI[s.data.weekday()]} if s else {}


class DlugiWeekend(DzienEntity, SensorEntity):
    _attr_icon = "mdi:beach"
    _attr_device_class = SensorDeviceClass.DATE

    def __init__(self, entry):
        super().__init__(entry, "dlugi_weekend", "Najbliższy długi weekend")

    @property
    def native_value(self):
        r = najblizszy_dlugi_weekend(dt_util.now().date())
        return r[0] if r else None

    @property
    def extra_state_attributes(self):
        today = dt_util.now().date()
        r = najblizszy_dlugi_weekend(today)
        if not r:
            return {}
        start, end, sw = r
        return {"od": start.isoformat(), "do": end.isoformat(), "dni": (end - start).days + 1, "swieta": sw,
                "za_dni": (start - today).days, "opis": f"{(end - start).days + 1} dni wolnego: {start.strftime('%d.%m')}–{end.strftime('%d.%m')} ({', '.join(sw)})"}
