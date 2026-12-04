# Diety řidičů

Webová aplikace pro řidiče: zápis cest a přejezdů hranic, výpočet tuzemských a zahraničních diet (v EUR i v Kč podle kurzu ČNB v den odjezdu) a PDF za týden nebo měsíc k odeslání přes WhatsApp. Testovací verze.

- `index.html` – celá aplikace
- `kurzy.json` – kurzy ČNB, každý pracovní den je doplní server (timer `diety-kurzy`, skript `update_kurzy.py`)
- `sazby.json` – sazby diet podle roku; na nový rok se přidá nový blok (např. `"2027": {...}`)
- `sw.js`, `manifest.json`, ikony – instalace na plochu a provoz bez signálu

Cesty se ukládají jen v zařízení řidiče, na server se nic neposílá.

Aplikace běží na https://k38k.pinas.cz/diety/. Tento GitHub repozitář je jen denní záloha ze serveru – úpravy se dělají na serveru, ne tady.
