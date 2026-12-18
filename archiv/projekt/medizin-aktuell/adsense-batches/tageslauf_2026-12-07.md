# Tageslauf 07.12.2026 – Zusammenführung, Nacharbeit, Stichprobe

- Zusammenführung: keine neuen batch_*.md seit 21.11.; alle Batch-Zeilen 01–17 stehen bereits im Hauptprotokoll. Hauptprotokoll unverändert.
- Nacharbeit: keine offenen oder fehlerhaften Paare (Bereinigungsliste vollständig erledigt).
- Stichprobe (3 Seiten, Batches 08, 10, 17):
  - 3442 Gicht (DE, Batch 08) – fachlich korrekt (Harnsäure-Zielwert < 6 mg/dl, Allopurinol/Febuxostat, Anfallsprophylaxe mit Colchicin, Harnsäure im Anfall oft normal, Kristallnachweis), HWG-konform, Pflichthinweis vorhanden, Quellen AWMF 060-005 (2024)/gesund.bund.de/Ärzteblatt verlinkt. Ohne Befund (kosmetisch: zwei kurze Definitionsabsätze oben, belassen).
  - 5159 Heart attack (EN, Batch 10) – Satz „Bypass surgery is rarely necessary.“ fachlich zu pauschal (Bypass ist z. B. bei Mehrgefäßerkrankung oft die bessere Wahl) → ersetzt durch „In some cases, for example when several coronary arteries are severely narrowed, bypass surgery is the better option.“ Gleiche Korrektur auf DE 3986 („Selten ist eine Bypass-Operation nötig.“ → „In manchen Fällen, etwa wenn mehrere Herzkranzgefäße stark verengt sind, ist eine Bypass-Operation die bessere Wahl.“). Sonst korrekt, HWG-konform.
  - 12546 Krätze (DE, Batch 17) – fachlich korrekt (Permethrin 1. Wahl, Ivermectin, Mitbehandlung, 60 °C, IfSG § 34), aber FAQ mit 6 Fragen, davon zwei inhaltsgleiche („Wie lange ist man mit Krätze ansteckend?“ / „… nach der Behandlung noch ansteckend?“) → kürzere Dublette entfernt, jetzt 5 Fragen.
- Alle 3 geänderten Seiten (3986, 5159, 12546) per wp_replace_in_post mit Hash-Guard gespeichert, gerendert 200, .ma-faq vorhanden, index unverändert. Cache-Control max-age=2678400 (Maßnahme 7) weiterhin offen.
- Zähler „Stichproben ohne Befund in Folge“: 0 (kleinere Befunde, sofort behoben). Die Abschlussmeldung vom 06.12. bleibt inhaltlich gültig (alle Seiten erledigt), die befundfreie Serie beginnt jedoch neu.
