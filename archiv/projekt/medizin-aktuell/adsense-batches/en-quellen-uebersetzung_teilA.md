# EN-Quellen-Übersetzung – Teil A (IDs ≥ 17000)

Lauf: 22./23.11.2026 (geplante Aufgabe, Auftrag Dr. G. Atalay)
Zuständigkeit: EN-Seiten (/en/, Sprache English) mit ID ≥ 17000. IDs < 17000 = Teil B (nicht angefasst). 4648 und 1658 nicht angefasst.

## Vorgehen
- Kandidaten: wp_search „(German)“, „Deutsche Gesellschaft“, „Patienteninformation“ (+ bekannte Liste). Ergebnis: 34 EN-Seiten ≥ 17000.
- Je Seite wp_get_post, dann gezielte wp_replace_in_page (expected_count geprüft, keine Volltext-Neuschreibung).
- Alle find/replace-Strings enthielten KEIN `href` – Links wurden technisch nicht berührt. Bei 17196 wurden nur Ankertexte (zwischen `>` und `</a>`) übersetzt; Nachkontrolle per wp_get_post: 15 Links, alle hrefs identisch.
- Regel: englische Beschreibung zuerst, deutscher Originaltitel in Anführungszeichen (“…”), Kennzeichnung „(in German)“; Institutionsabkürzungen beibehalten; „(German)“ hinter Links → „(in German)“.
- Keine Quelle gelöscht, zusammengeführt oder umsortiert. Keine Slugs/Status geändert.
- Alle 34 Seiten danach mit wp_verify_rendered_page geprüft: HTTP 200.

## Protokoll je Seite
| ID | URL | übersetzte Zeilen | Links vorher | Links nachher |
|---|---|---|---|---|
| 17324 | /en/molluscum-contagiosum-causes-transmission-and-treatment/ | 2 | 16 | 16 |
| 17320 | /en/lichen-planus-symptoms-and-treatment/ | 1 | 15 | 15 |
| 17316 | /en/tattoo-removal-laser-procedure-risks-and-limits/ | 7 | 19 | 19 |
| 17312 | /en/prp-therapy-platelet-rich-plasma-effect-evidence-risks/ | 3 | 16 | 16 |
| 17308 | /en/arm-lift-brachioplasty-procedure-scars-risks-and-costs/ | 5 | 17 | 17 |
| 17304 | /en/scar-revision-methods-timing-and-limits/ | 4 | 17 | 17 |
| 17300 | /en/zirconia-ceramic-implants-pros-and-cons/ | 7 | 14 | 14 |
| 17296 | /en/tartar-how-it-forms-removal-and-prevention/ | 6 | 19 | 19 |
| 17292 | /en/dental-anxiety-causes-help-and-treatment/ | 7 | 16 | 16 |
| 17288 | /en/immediate-implant-placement-requirements-procedure-risks/ | 2 | 15 | 15 |
| 17284 | /en/inlays-and-onlays-materials-procedure-and-costs/ | 5 | 19 | 19 |
| 17280 | /en/dentures-partial-and-complete-dentures-fit-and-care/ | 4 | 17 | 17 |
| 17275 | /en/medication-related-osteonecrosis-of-the-jaw/ | 3 | 15 | 15 |
| 17272 | /en/skin-boosters-effect-procedure-risks-and-limits/ | 3 | 16 | 16 |
| 17268 | /en/skin-ageing-causes-prevention-and-treatment/ | 6 | 19 | 19 |
| 17263 | /en/seborrhoeic-keratosis-recognising-and-removing/ | 3 | 16 | 16 |
| 17260 | /en/braces-types-procedure-risks-and-costs/ | 6 | 13 | 13 |
| 17255 | /en/dental-bridge-types-procedure-durability-and-costs/ | 5 | 16 | 16 |
| 17252 | /en/gum-inflammation-gingivitis-causes-and-help/ | 6 | 19 | 19 |
| 17247 | /en/mouth-ulcers-aphthae-causes-relief-and-when-to-see-a-doctor/ | 1 | 16 | 16 |
| 17244 | /en/stretch-marks-striae-causes-and-treatment/ | 1 | 15 | 15 |
| 17240 | /en/scabies-symptoms-treatment-and-contagion/ | 5 | 19 | 19 |
| 17233 | /en/hifu-treatment-effect-procedure-risks-and-limits/ | 4 | 16 | 16 |
| 17232 | /en/chalky-teeth-mih-causes-signs-and-treatment/ | 3 | 15 | 15 |
| 17228 | /en/scars-and-keloids-causes-prevention-and-treatment/ | 4 | 17 | 17 |
| 17224 | /en/fat-dissolving-injections-effect-limits-and-risks/ | 1 | 19 | 19 |
| 17220 | /en/sensitive-teeth-causes-relief-and-treatment/ | 1 | 17 | 17 |
| 17216 | /en/dry-mouth-xerostomia-causes-and-what-helps/ | 4 | 18 | 18 |
| 17212 | /en/radiofrequency-skin-tightening-effect-procedure-risks/ | 6 | 18 | 18 |
| 17208 | /en/dental-fillings-materials-durability-and-costs/ | 7 | 19 | 19 |
| 17204 | /en/peri-implantitis-causes-signs-and-treatment/ | 4 | 17 | 17 |
| 17200 | /en/hidradenitis-suppurativa-symptoms-and-treatment/ | 6 | 18 | 18 |
| 17196 | /en/laser-skin-resurfacing-methods-procedure-and-risks/ | 5 | 15 | 15 |
| 17191 | /en/capsular-contracture-causes-grades-and-treatment/ | 4 | 17 | 17 |

**Summe: 34 Seiten, 141 übersetzte Quellenzeilen, Link-Anzahl überall unverändert, keine Quelle entfernt.**

## Hinweise
- Linkzählung „vorher“ aus wp_get_post vor der Änderung; „nachher“ identisch, da kein find/replace einen Link-Tag (`<a href=…`) enthielt (Stichprobe 17196 nachgezählt).
- Im Fließtext absichtlich belassen: erklärende deutsche Fachbegriffe in Klammern, z. B. „Medical Service (Medizinischer Dienst)“, „cosmetic surgeon (Schönheitschirurg)“ (17308) – das sind Erläuterungen, keine störenden Textteile.
- Deutsche Titel stehen weiterhin als Originaltitel in Anführungszeichen (gewollt laut Regel), daher finden Suchen nach „Leitlinie“/„Patienteninformation“ diese Seiten weiterhin.
- Eigennamen von Zeitschriften (z. B. Deutsche Zahnärztliche Zeitschrift, Journal der Deutschen Dermatologischen Gesellschaft) unverändert bzw. mit englischer Erläuterung ergänzt.
- Fehler: keine.
