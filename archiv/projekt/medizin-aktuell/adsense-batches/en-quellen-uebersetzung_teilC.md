# EN-Quellen-Übersetzung – Teil C

Lauf: 23.11.2026 (geplante Aufgabe, Auftrag Dr. G. Atalay vom 23.11.2026). Fortsetzung von Teil A/B; dort erledigte Seiten nicht erneut bearbeitet.

## Vorgehen
- Kandidaten: „Offen“-Liste aus Teil B + wp_search „Gesundheitsinformationen des Instituts“ / „Nationales Gesundheitsportal“ (nur /en/-URLs). Dabei 15 neue EN-Themenseiten mit unübersetzter IQWiG-Zeile gefunden.
- Änderung nur per wp_replace_in_page / wp_replace_in_post, expected_count 1, find-Strings ohne href (nur Text bzw. Linktext). Alle Ersetzungen „verified: true“.
- Regel wie Teil A/B: englische Beschreibung zuerst, Originaltitel in „…“, „(in German)“; Abkürzungen beibehalten.
- Danach wp_verify_rendered_page: alle geänderten Seiten HTTP 200.
- Geprüft: 40 Seiten (Höchstgrenze). Keine Quelle gelöscht, kein href geändert, nichts zusammengeführt, keine Slugs/Status geändert. Deutsche Seiten und WUNDREPAIR 4648/1658/2290/4695 nicht angefasst.

## Geänderte Seiten (20)

| ID | URL (/en/…) | Zeilen | Links vorher/nachher | HTTP |
|---|---|---|---|---|
| 4903 | constipation-causes-help-and-warning-signs | 2 | 4/4 | 200 |
| 4846 | athletes-foot-symptoms-treatment-and-prevention | 1 | 12/12 | 200 |
| 4861 | flu-influenza-symptoms-vaccination-and-treatment | 3 | 14/14 | 200 |
| 4882 | cystitis-symptoms-treatment-and-prevention | 2 | 14/14 | 200 |
| 4966 | sleep-disorders-insomnia-causes-and-help | 2 | 17/17 | 200 |
| 4867 | haemorrhoids-symptoms-grades-and-treatment | 2 | 15/15 | 200 |
| 4959 | varicose-veins-causes-risks-and-treatment | 3 | 17/17 | 200 |
| 4891 | lactose-intolerance-symptoms-test-and-diet | 2 | 16/16 | 200 |
| 4934 | irritable-bowel-syndrome-symptoms-diagnosis-and-treatment | 2 | 17/17 | 200 |
| 5002 | high-blood-pressure-hypertension-values-consequences-treatment | 3 | 19/19 | 200 |
| 4906 | iron-deficiency-causes-symptoms-and-treatment | 2 | 13/13 | 200 |
| 4915 | psoriasis-causes-and-treatment | 2 | 15/15 | 200 |
| 4943 | rosacea-symptoms-triggers-and-treatment | 2 | 17/17 | 200 |
| 4998 | atopic-eczema-causes-flare-ups-and-treatment | 2 | 17/17 | 200 |
| 5014 | acne-causes-types-and-treatment | 2 | 16/16 | 200 |
| 12294 | ai-laser-medicine-ai-act-mdr-gdpr (Beitrag, Linktext BÄK-Stellungnahme) | 1 | 25/25 | 200 |
| 5109 | migraine-and-diet (Beitrag, Linktext) | 1 | 2/2 | 200 |
| 4757 | ai-in-ophthalmology-retinal-examination-goes-automated (Beitrag, Linktext) | 1 | 12/12 | 200 |
| 15215 | myth-check-cold-weather-sick (Beitrag, Linktext) | 1 | 9/9 | 200 |
| 10957 | medical-encyclopedia/c/conjunctivitis (RKI-Ratgeber) | 1 | 12/12 | 200 |

**Summe: 20 Seiten geändert, 37 übersetzte Zeilen. Keine Quelle entfernt, kein href geändert.**

## Geprüft ohne Änderungsbedarf (20)
- Laser-Medizin EN: 12205, 12201, 12193, 12189, 12185, 12177, 12157, 12149 (Quellen englisch mit „(German)“; Eigenname „Springer Medizin“ belassen).
- Laser & AI: 12279, 12273 (Eigenname „Rosenfluh/Dermatologie & Ästhetische Medizin“ belassen).
- 12216 Treatment companion: nur per Dry-Run gesucht; „Leitlinie“, „abgerufen“, „englisch“, „Deutsche Gesellschaft“ nicht vorhanden; „/Patienteninformation“ nur in URL → nicht angefasst.
- EN-Lexikon: 16691, 14566, 14392, 12477, 12462, 12461, 10931, 8611, 8607.

## Hinweise
- 5002: ESH-Leitlinie (europäisch, deutscher Titel) mit „(German title)“ statt „(in German)“ gekennzeichnet – ggf. prüfen.
- 4906 ist bereits vorher noindex (unverändert).
- Eigennamen belassen: „Epidemiologisches Bulletin“ (4861), Linktext „register.awmf.org“.

## Offen (nächster Lauf)
- EN-Lexikon: 7063, 7030, 7047, 6939.
- Systematische wp_search-Runde „abgerufen“, „englisch“, „Patienteninformation“, „Leitlinie“ (nur /en/) in diesem Lauf wegen 40-Seiten-Grenze nicht mehr durchgeführt.

## Fehler
- Keine.
