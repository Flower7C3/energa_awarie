# Przykład `local_packages` na t630

Na instancji HA **nie używamy** już `energa_alerty.yaml` z automatyzacjami YAML — tylko blueprinty z integracji.

| Plik na HA | Rola |
|------------|------|
| `energia_wylaczenia.yaml` | Komentarz / dokumentacja (encje z integracji) |
| ~~`energa_alerty.yaml`~~ | **Usunięty** — zastąpione importem blueprintów |

Po usunięciu pakietu przeładuj automatyzacje w HA i zaimportuj szablony z `custom_components/energa_awarie/blueprints/automation/`.

Katalog `config/fixtures/` na t630 **usunięty** (narzędzie testowe Toruń — konfiguruj drugi obszar z UI integracji).