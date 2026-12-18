# Batch 08 – Sonderlauf 21.11.2026

Doppelungs-Prüfung (wp_search DE+EN, inkl. Synonyme): Für alle 5 Themen gibt es KEINE eigene Begriffsseite und keinen Beitrag zum selben Thema (nur verwandte Seiten wie Harnsäure, Beta-Blocker, Langzeit-EKG, TSH, Burnout). Darum alle Paare ausgebaut (2b).
Je Seite ergänzt: Antwortabsatz oben, 2 neue Fachabschnitte, ma-warn „Wann zum Arzt?“, ma-faq (DE 4 Fragen, EN 3–4), 2–3 interne Links, 3–4 verlinkte und geprüfte Quellen (NVL/AWMF/ESC/gesund.bund.de/NHS u. a.), Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung.“, Rank-Math-Titel, -Beschreibung und focus_keyword. Bestehender Text bleibt erhalten (nur per wp_replace_in_page ergänzt, expected_count 1). Python-Prüfung ok (keine Backslashes, kein JavaScript, HTML ausgeglichen). Alle 10 URLs liefern Status 200.

| Datum | DE-ID | EN-ID | Thema | Ergebnis | Auffälligkeiten |
|---|---|---|---|---|---|
| 21.11.2026 | 3437 | 5031 | Depression | ausgebaut DE ca. 425→895, EN ca. 510→1015 Wörter | EN etwas über 900 Wörter (Krisenhinweis DE + UK) |
| 21.11.2026 | 3439 | 4979 | Vorhofflimmern | ausgebaut DE ca. 380→865, EN ca. 460→990 Wörter | alte h2 „Wann zum Arzt?“ umbenannt in „Abklärung beim Arzt“ / „Seeing a doctor“ (Text unverändert) |
| 21.11.2026 | 3440 | 5006 | Herzinsuffizienz | ausgebaut DE ca. 425→865, EN ca. 490→970 Wörter | h2 „Selbstkontrolle und Warnzeichen“ → „Selbstkontrolle im Alltag“ |
| 21.11.2026 | 3441 | 4947 | Hashimoto | ausgebaut DE ca. 400→790, EN ca. 465→935 Wörter | h2 „Wann zum Arzt?“ → „Untersuchung und Kontrollen“ |
| 21.11.2026 | 3442 | 4927 | Gicht | ausgebaut DE ca. 410→845, EN ca. 455→940 Wörter | h2 „Wann zum Arzt?“ → „Ärztliche Abklärung“ |

## Auffälligkeiten (nicht repariert)
- Cloudflare-Cache: 6 der 10 Seiten (3439, 4979, 3440, 5006, 3442, 4927) liefern nach dem Speichern noch die alte Fassung (cf-cache-status HIT, max-age 31 Tage). Gespeichert ist richtig, die Seite neu zu laden zeigt die neue Fassung. Cloudflare-Cache leeren (Maßnahme Nr. 7) wäre sinnvoll, sonst sieht Google die alte Fassung bis zu 31 Tage.
- EN-Themenseiten verlinken in Brotkrumen und „Related terms“ weiterhin auf das DEUTSCHE Lexikon (/medizin-lexikon/…).
- JSON-LD dateModified steht noch auf 2026-10-23 (nicht geändert); im Text steht „Aktualisiert: November 2026“.
