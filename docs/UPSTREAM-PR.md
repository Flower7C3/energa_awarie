# Propozycja PR do chauek/energa_awarie

## 1.3.0 — kalendarz i powiadomienia

### Nowe

- **Tryb kalendarza** przy konfiguracji: własna encja `calendar`, dopisywanie do istniejącego kalendarza lub wyłączenie.
- **Opcje integracji** — zmiana trybu kalendarza bez rekonfiguracji lokalizacji.
- **Blueprinty:** trwa planowane wyłączenie, koniec planowanego, przypomnienie 1 dzień przed; notify w „planowane blisko”.
- Migracja `config entry` minor **10** (`calendar_mode` z legacy `calendar_entity`).

### Bez zmiany modelu 1.2.0

Encje: `active_outage`, `planned_outage_soon`, `planned_outage` (sensor dni).

## Test plan

1. Nowy wpis: wybór **kalendarz integracji** → encja `calendar.energa_awarie_*` z planami.
2. **Opcje** → przełącz na zewnętrzny kalendarz → wydarzenia po odświeżeniu feedu.
3. Import blueprintu „jutro” / „trwa planowane” + opcjonalny `notify.mobile_app_*`.

## Wersja

`manifest.json` → **1.3.0**

## Historia 1.2.0 (wcześniejszy PR)

- Encje na wpis: binary awaria, binary trwające planowe, sensor dni do planu.
- Coordinator, reconfigure, migrate minor 9, blueprinty awarii.