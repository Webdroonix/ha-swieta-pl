"""Polskie święta: ustawowo wolne, ruchome (od Wielkanocy) i obchody."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from functools import lru_cache


@dataclass(frozen=True)
class Swieto:
    data: date
    nazwa: str
    wolne: bool  # dzień ustawowo wolny od pracy
    opis: str


def wielkanoc(y: int) -> date:
    """Algorytm Meeusa/Jonesa/Butchera."""
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month = (h + l_ - 7 * m + 114) // 31
    day = ((h + l_ - 7 * m + 114) % 31) + 1
    return date(y, month, day)


STALE = {
    (1, 1): ("Nowy Rok", True, "Szczęśliwego Nowego Roku!"),
    (1, 6): ("Trzech Króli", True, "Święto Objawienia Pańskiego. Pamiętajcie o K+M+B na drzwiach."),
    (1, 21): ("Dzień Babci", False, "Pamiętajcie o życzeniach dla babci."),
    (1, 22): ("Dzień Dziadka", False, "Pamiętajcie o życzeniach dla dziadka."),
    (2, 14): ("Walentynki", False, "Święto zakochanych."),
    (3, 8): ("Dzień Kobiet", False, "Wszystkiego najlepszego dla wszystkich pań!"),
    (4, 1): ("Prima aprilis", False, "Uważajcie, komu wierzycie!"),
    (5, 1): ("Święto Pracy", True, "Zaczyna się majówka!"),
    (5, 2): ("Dzień Flagi", False, "Dzień Flagi Rzeczypospolitej Polskiej."),
    (5, 3): ("Święto Konstytucji 3 Maja", True, "Rocznica uchwalenia Konstytucji 3 Maja (1791)."),
    (5, 26): ("Dzień Matki", False, "Wszystkiego najlepszego dla mamy!"),
    (6, 1): ("Dzień Dziecka", False, "Wszystkiego najlepszego dla dzieci!"),
    (6, 23): ("Dzień Ojca", False, "Wszystkiego najlepszego dla taty!"),
    (8, 15): ("Wniebowzięcie NMP i Święto Wojska Polskiego", True, "Rocznica Bitwy Warszawskiej (1920)."),
    (9, 30): ("Dzień Chłopaka", False, "Wszystkiego najlepszego dla chłopaków!"),
    (10, 14): ("Dzień Edukacji Narodowej", False, "Dzień Nauczyciela."),
    (11, 1): ("Wszystkich Świętych", True, "Uwaga na drogach – duży ruch przy cmentarzach."),
    (11, 2): ("Zaduszki", False, "Dzień pamięci o zmarłych."),
    (11, 11): ("Narodowe Święto Niepodległości", True, "Rocznica odzyskania niepodległości (1918)."),
    (11, 29): ("Andrzejki", False, "Wieczór wróżb i lania wosku."),
    (12, 4): ("Barbórka", False, "Święto górników."),
    (12, 6): ("Mikołajki", False, "Sprawdźcie buty!"),
    (12, 24): ("Wigilia", True, "Wypatrujcie pierwszej gwiazdki!"),
    (12, 25): ("Boże Narodzenie", True, "Wesołych Świąt!"),
    (12, 26): ("Drugi dzień świąt", True, "Drugi dzień Bożego Narodzenia."),
    (12, 31): ("Sylwester", False, "Ostatni dzień roku – do zobaczenia w nowym!"),
}

RUCHOME = [  # przesunięcie od Wielkanocy
    (-52, "Tłusty Czwartek", False, "Czas na pączki i faworki!"),
    (-46, "Środa Popielcowa", False, "Początek Wielkiego Postu."),
    (-7, "Niedziela Palmowa", False, "Za tydzień Wielkanoc."),
    (-3, "Wielki Czwartek", False, "Początek Triduum Paschalnego."),
    (-2, "Wielki Piątek", False, ""),
    (-1, "Wielka Sobota", False, "Święcenie pokarmów – pamiętajcie o koszyczku."),
    (0, "Wielkanoc", True, "Wesołych Świąt Wielkanocnych!"),
    (1, "Poniedziałek Wielkanocny", True, "Śmigus-dyngus – uważajcie na wodę!"),
    (49, "Zielone Świątki", True, "Zesłanie Ducha Świętego."),
    (60, "Boże Ciało", True, "Mogą być utrudnienia na drogach przez procesje."),
]


@lru_cache(maxsize=16)
def swieta_roku(y: int) -> tuple[Swieto, ...]:
    out: dict[date, Swieto] = {}
    for (m, d), (n, w, o) in STALE.items():
        if (m, d) == (12, 24) and y < 2025:
            w = False  # Wigilia wolna od 2025 r.
        out[date(y, m, d)] = Swieto(date(y, m, d), n, w, o)
    e = wielkanoc(y)
    for off, n, w, o in RUCHOME:
        dt = e + timedelta(days=off)
        prev = out.get(dt)
        if prev and prev.wolne and not w:
            continue
        out[dt] = Swieto(dt, n, w, o)
    return tuple(sorted(out.values(), key=lambda s: s.data))


def swieto(dt: date) -> Swieto | None:
    return next((s for s in swieta_roku(dt.year) if s.data == dt), None)


def wolny(dt: date) -> bool:
    """Dzień wolny: niedziela, sobota albo święto ustawowe."""
    s = swieto(dt)
    return dt.weekday() >= 5 or bool(s and s.wolne)


def najblizsze_wolne_swieto(od: date) -> Swieto | None:
    for y in (od.year, od.year + 1):
        for s in swieta_roku(y):
            if s.wolne and s.data >= od:
                return s
    return None


def najblizszy_dlugi_weekend(od: date, min_dni: int = 3) -> tuple[date, date, list[str]] | None:
    """Ciąg ≥3 wolnych dni, w którym jest przynajmniej jedno święto ustawowe."""
    d = od
    end = od + timedelta(days=400)
    while d <= end:
        if wolny(d):
            start = d
            while wolny(d + timedelta(days=1)):
                d += timedelta(days=1)
            dni = (d - start).days + 1
            sw = [s.nazwa for x in range(dni) if (s := swieto(start + timedelta(days=x))) and s.wolne]
            if dni >= min_dni and sw:
                return start, d, sw
        d += timedelta(days=1)
    return None
