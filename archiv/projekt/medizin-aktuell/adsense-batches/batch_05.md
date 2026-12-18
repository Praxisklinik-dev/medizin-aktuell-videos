# AdSense-Bereinigung – Batch 05 (Sonderlauf 21.11.2026)

Vorgabe: Paare 3130/4991, 3434/5071, 3132/4882, 3133/4897, 3139/4861. Teil B entfällt. Wortzahlen: „vorher“ geschätzt aus der Bytegröße (ca.), „nachher“ gezählt (gesamter sichtbarer Text inkl. Links/Quellen; reiner Fließtext in Klammern).

| Datum | DE-ID | EN-ID | Thema | Ergebnis | Auffälligkeiten |
|---|---|---|---|---|---|
| 21.11.2026 | 3130 | 4991 | Diabetes Typ 2 | ausgebaut DE ca. 420→880 (775), EN ca. 450→1025 (909) Wörter; als vertiefte Typ-2-Seite behalten (klar abgegrenzt vom Überblick 3434), Querverweise in beide Richtungen; Rank Math neu | keine Doppelung im Sinne von noindex: 3434 = Überblick aller Formen, 3130 = Typ-2-Vertiefung (Risiko, Prädiabetes, Stufentherapie, Remission, Kontrollen) |
| 21.11.2026 | 3434 | 5071 | Diabetes mellitus | ausgebaut DE ca. 500→875 (765), EN ca. 560→1051 (930) Wörter; Überblick (Typ 1/LADA, Gestationsdiabetes, MODY/Typ 3c, Grenzwerte, Unterzuckerung, Ketoazidose-Warnzeichen); alte Rubrik „Wann zum Arzt?“ in „Vorsorge und Kontrolle“ umbenannt (Text behalten) + ma-warn | EN-Texte leicht über 900 Wörter Fließtext |
| 21.11.2026 | 3132 | 4882 | Blasenentzündung | ausgebaut DE ca. 360→813 (709), EN ca. 400→899 (784) Wörter; S3-Leitlinie HWI 2024 (043-044) eingearbeitet | Begriffsseite Pyelonephritis (15612/15618) ist eigenes Thema – keine Doppelung |
| 21.11.2026 | 3133 | 4897 | Erkältung | ausgebaut DE ca. 370→778 (695), EN ca. 410→875 (782) Wörter | keine Doppelung (Husten/Halsschmerzen sind eigene Begriffsseiten, verlinkt) |
| 21.11.2026 | 3139 | 4861 | Grippe (Influenza) | NICHT bearbeitet – bereits am 21.11. um 00:10 UTC von einem Parallellauf ausgebaut (DE 8,6 KB, EN 8,2 KB, ma-warn, ma-faq, Quellen RKI/STIKO/WHO) | Doppelte Zuteilung zwischen Läufen; Seite 3139 verlinkt /medizin-lexikon/c/covid-19/ – Existenz der DE-Seite nicht geprüft |

Allgemein: Alle 8 Seiten mit python geprüft (keine Backslashes, nur JSON-LD-Script wie bisher, HTML wohlgeformt), wp_verify_rendered_page 200 mit .ma-faq. Rank Math Titel/Beschreibung/focus_keyword gesetzt. Kein noindex gesetzt.
Auffälligkeit (alle EN-Themenseiten): Brotkrumen und „Related terms“ verlinken auf deutsche Lexikon-Anker (/medizin-lexikon/x/#…) statt /en/medical-encyclopedia/ – gesammelt korrigieren.
