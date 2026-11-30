<img src="images/icon.png" width="96" align="right" alt="ikona">

# 🇵🇱 Polskie święta i dni wolne (Home Assistant)

[![HACS](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz) [![Release](https://img.shields.io/github/v/release/Webdroonix/ha-swieta-pl)](https://github.com/Webdroonix/ha-swieta-pl/releases) [![Validate](https://github.com/Webdroonix/ha-swieta-pl/actions/workflows/validate.yml/badge.svg)](https://github.com/Webdroonix/ha-swieta-pl/actions/workflows/validate.yml) ![License](https://img.shields.io/github/license/Webdroonix/ha-swieta-pl)

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Webdroonix&repository=ha-swieta-pl&category=integration)

Wszystkie polskie święta **bez internetu i bez API** – ustawowo wolne, ruchome (liczone od Wielkanocy) i obchody
(Dzień Matki, Tłusty Czwartek, Andrzejki…). Do automatyzacji typu *„nie budź w święto”*, *„jutro wolne – nie włączaj budzika”*,
*„za 3 dni długi weekend”*.

*Polish public holidays, moving feasts and observances – offline, no API.* (English below)

## Encje
| Encja | Przykład | Opis |
|---|---|---|
| `binary_sensor.polskie_swieta_dzis_wolne` | `on` (`powod: weekend`) | dziś wolne: weekend albo święto ustawowe |
| `binary_sensor.polskie_swieta_jutro_wolne` | `off` | jutro wolne |
| `sensor.polskie_swieta_dzis` | `Andrzejki` / `zwykły dzień` | atrybuty: `wolne`, `swieto_ustawowe`, `opis`, `wielkanoc` |
| `sensor.polskie_swieta_jutro` | `zwykły dzień` | |
| `sensor.polskie_swieta_najblizsze_swieto_wolne_od_pracy` | `2026-12-24` | `nazwa: Wigilia`, `za_dni: 25` |
| `sensor.polskie_swieta_najblizszy_dlugi_weekend` | `2026-12-24` | `opis: 4 dni wolnego: 24.12–27.12 (Wigilia, Boże Narodzenie, Drugi dzień świąt)` |
| `calendar.polskie_swieta_kalendarz` | | wszystkie święta na każdy rok (🇵🇱 = dzień wolny) |

Uwzględnia: Wielkanoc (algorytm Meeusa), Boże Ciało, Zielone Świątki, Tłusty Czwartek, Popielec, Triduum,
**Wigilię wolną od 2025 r.**, 11 listopada, 3 maja, 15 sierpnia i inne. Encje przeliczają się same o północy.

## Instalacja
HACS → ⋮ → *Własne repozytoria* → `https://github.com/Webdroonix/ha-swieta-pl`, kategoria **Integracja** → Pobierz → restart HA
→ Ustawienia → Urządzenia i usługi → **Dodaj integrację** → „Polskie święta i dni wolne”.

## Przykład: budzik tylko w dni robocze
```yaml
automation:
  - triggers:
      - trigger: time
        at: "06:30:00"
    conditions:
      - condition: state
        entity_id: binary_sensor.polskie_swieta_dzis_wolne
        state: "off"
    actions:
      - action: light.turn_on
        target: {entity_id: light.sypialnia}
```

---
## English
Offline Polish holiday calendar for Home Assistant: day-off binary sensors for today/tomorrow (weekend or public holiday),
holiday name sensors, next public holiday, next long weekend and a calendar entity. Install via HACS (custom repository,
category *Integration*) and add the “Polskie święta i dni wolne” integration.

## Licencja / License
MIT
