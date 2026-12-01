# Energa Awarie (Home Assistant)

Integracja monitoruje **planowane wyłączenia** i **bieżące awarie** Energa Operator dla wybranej lokalizacji (powiat, gmina, opcjonalnie miasto i ulica).

Fork rozwojowy ([Flower7C3](https://github.com/Flower7C3/energa_awarie)) na bazie [chauek/energa_awarie](https://github.com/chauek/energa_awarie). Docelowo część zmian trafi do upstream.

**English summary:** [README.en.md](README.en.md) · **Blueprinty:** [docs/BLUEPRINTS.md](docs/BLUEPRINTS.md)

## Funkcje

### Od 1.3.0

| Encja / usługa | Typ | Znaczenie |
|----------------|-----|-----------|
| **Planowane wyłączenia** | `calendar` (opcjonalnie) | Własny kalendarz integracji z planami Energi |
| **Opcje integracji** | UI | Zmiana trybu kalendarza bez ponownego wpisywania gminy |

Tryb kalendarza (konfiguracja, rekonfiguracja lub **Opcje**):

- **Kalendarz integracji** — encja `calendar.*` w HA
- **Istniejący kalendarz** — dopisywanie wydarzeń (`calendar.create_event`)
- **Bez kalendarza**

Dodatkowe blueprinty: trwa planowane, koniec planowanego, przypomnienie 1 dzień przed (szczegóły: [docs/BLUEPRINTS.md](docs/BLUEPRINTS.md)).

### Od 1.2.0

| Encja | Typ | Znaczenie |
|-------|-----|-----------|
| **Awaria aktywna** | `binary_sensor` (`problem`) | Trwa awaria — też panel **`/maintenance`** |
| **Wyłączenie planowane** | `binary_sensor` (`problem`) | Trwa planowe wyłączenie |
| **Planowane wyłączenie** | `sensor` (dni) | Dni do najbliższego planu + atrybut `outages` |

Ponadto:

- **Rekonfiguracja** (powiat → gmina/miasto z API Energi) — jedno urządzenie na wpis (`entry_id`).
- **Lista powiatów** z wyszukiwaniem; podpowiedzi gmin/miast z JSON operatora.
- **Blueprinty** powiadomień (import z integracji).

## Instalacja

### HACS (zalecane)

1. Dodaj repozytorium jako [niestandardowe](https://hacs.xyz/docs/faq/custom_repositories/) (typ: **Integration**):
   - `https://github.com/Flower7C3/energa_awarie` (fork z patchami), albo
   - `https://github.com/chauek/energa_awarie` (upstream — starszy zestaw funkcji).
2. Zainstaluj **Energa Awarie** i zrestartuj Home Assistant.

### Ręczna

Skopiuj `custom_components/energa_awarie` do `config/custom_components/`, restart.

## Konfiguracja

**Ustawienia → Urządzenia i usługi → Dodaj integrację → Energa Awarie**

1. Wybierz **powiat** (lista).
2. **Gmina** (wymagana), **miasto** / **ulica** (opcjonalnie).
3. **Tryb kalendarza** — integracja / istniejący / brak.

**Rekonfiguracja** = powiat, gmina, adres i kalendarz. **Opcje** = sam tryb kalendarza (bez zmiany lokalizacji).

Jedna konfiguracja = jedno urządzenie (2× binary, sensor, opcjonalnie kalendarz). Unikalność: `powiat + gmina + miasto + ulica`.

Po aktualizacji z wersji „jeden sensor” usuń starą encję z rejestru, jeśli została sierotą.

## Źródła danych

| Feed | URL HTML | Zastosowanie |
|------|----------|----------------|
| Planowane | [wylaczenia-planowane](https://energa-operator.pl/uslugi/awarie-i-wylaczenia/wylaczenia-planowane) | Sensor planowanych |
| Bieżące | [wylaczenia-biezace](https://energa-operator.pl/uslugi/awarie-i-wylaczenia/wylaczenia-biezace) (`nPrMap2024` / `data-shutdowns`) | Binary awarii aktywnej |

Strona oddziału (np. `/wylaczenia-biezace/torun`) to ten sam JSON z filtrem `dept` w UI — integracja filtruje po lokalizacji w HA, nie po całym oddziale.

## Blueprinty i alerty

Gotowe szablony w:

`custom_components/energa_awarie/blueprints/automation/`

- **Awaria aktywna**, **planowane blisko**, **koniec awarii**
- **Trwa planowane**, **koniec planowanego**, **1 dzień przed** (1.3.0)

Import: **Ustawienia → Automatyzacje → Utwórz automatyzację → Importuj blueprint** (lub wybór z listy po instalacji integracji).

Panel **Energy** (`/energy/electricity`) nie obsługuje alertów wyłączeń — tylko statystyki zużycia (np. osobna integracja licznika). **Alerty:** importuj blueprinty z integracji (trafiają do `automations.yaml` w HA — usuwalne z UI); nie trzymaj duplikatów w `packages` YAML.

## Wdrożenie z monorepo `t630`

```bash
rsync -a --delete --exclude __pycache__ \
  github/energa_awarie/custom_components/energa_awarie/ \
  opt/homeassistant/config/custom_components/energa_awarie/
```

## Zrzuty (upstream)

![Sensor](./docs/sensor.png)  
![Kalendarz](./docs/event.png)

## Licencja

MIT (jak upstream).