# SEO-Maßnahmen medizin-aktuell.eu – Stand 28.10.2026

## Lexikon-Umfang
- 28.10.: zwei Begriffspakete hochgeladen.
  - Paket h: 254 Begriffe, Datei data/p2026_10_28h.py. Themen: Histologie, Embryologie, Infektiologie, Gesundheitswesen, Notfall, EKG, Psychotherapie, Pädiatrie, Gynäkologie, Naturheilkunde mit Evidenzhinweis, Ästhetik mit Risiken.
  - Paket i: 14 Begriffe zu den neuen ausführlichen Seiten, Datei data/p2026_10_28i.py.
- Nach der Qualitätsbereinigung (14 Dubletten entfernt) umfasst der Index 7192 Einträge, ohne doppelte Slugs oder Namen.
- Die Zahl der Begriffe auf der Portalseite wird per JavaScript aus dem Index berechnet. Ein fester Zähler muss deshalb nicht gepflegt werden.

### Qualitätsrunde (28.10.)
- 78 sehr kurze Texte (unter 70 Zeichen) wurden ausgebaut.
- 14 Dubletten wurden zusammengeführt, z. B.:
  - laserhaarentfernung → laser-haarentfernung
  - homozystinurie → homocystinurie
  - fruktosamin → fructosamin
  - querschnittsstudie → querschnittstudie
  - olekranon → olecranon
  - fahr-syndrom → fahr-krankheit
- Die Namen der entfernten Einträge sind als Synonyme beim jeweils behaltenen Eintrag hinterlegt.
- Die Dublettenprüfung arbeitet mit Schlüsselnormalisierung: c/k/z, ph/f, y/i, Doppelbuchstaben, Plural sowie Zusätze wie -krankheit/-syndrom.
- Riskante Kurz-Akronyme werden nicht als Synonym gesetzt.

## Ausführliche Lexikon-Seiten (62, alle Kinder von Seite 2822)
Jede Seite hat einen Quellen-Abschnitt (ul.ma-lex-src), einen Hinweis, JSON-LD vom Typ MedicalWebPage sowie Rank-Math-Titel und -Beschreibung. Verlinkt ist jede Seite über:
- p.ma-lex-more unter dem Kurzeintrag auf der Buchstabenseite,
- section.ma-lex-feature auf der Portalseite.

- Paket 1 (22.10., IDs 3033–3060): akne, neurodermitis, rosazea, psoriasis, melasma, cellulite, vitamin-d, eisenmangel, bluthochdruck, sodbrennen-reflux, reizdarmsyndrom, heuschnupfen, laktoseintoleranz, schilddruesenunterfunktion, guertelrose, krampfadern, haemorrhoiden, schlafstoerungen-insomnie, kollagen, lipoedem
- Paket aus einer anderen Sitzung (22.10., IDs 3130–3163): diabetes-typ-2, blasenentzuendung, erkaeltung, grippe-influenza, nagelpilz, fusspilz, lippenherpes, verstopfung, durchfall, starkes-schwitzen, trockene-augen, nasennebenhoehlenentzuendung
- Paket 2 (23.10., IDs 3433–3452): migraene, diabetes-mellitus, arthrose, osteoporose, depression, asthma, vorhofflimmern, herzinsuffizienz, hashimoto, gicht, endometriose, pcos, haarausfall, botulinumtoxin, hyaluronsaeure, fettleber, tinnitus, rueckenschmerzen, wechseljahre, erektile-dysfunktion
- Paket 3 (28.10.), Quelltexte in seo/pages3.py:
  | Seite | ID |
  |---|---|
  | schlaganfall | 3984 |
  | herzinfarkt | 3986 |
  | angststoerungen | 3987 |
  | copd | 3988 |
  | demenz | 3989 |
  | parkinson | 3994 |
  | zoeliakie | 3995 |
  | nierensteine | 3996 |
  | bandscheibenvorfall | 4000 |
  | hautkrebs | 4001 |
  - Die Quellen sind AWMF-/NVL-Leitlinien mit Registernummer, außerdem ESC, GOLD, EAU, BfS, G-BA und Lancet Commission.
  - Alle 10 Seiten liefern HTTP 200 (geprüft am 28.10.).

### Portal-Feature neu gegliedert (28.10.)
Die frühere Gliederung hatte einen Sammelblock „Herz, Gefäße und Venen“ mit fachfremden Themen. Jetzt gibt es 8 Gruppen mit zusammen 62 Seiten:
1. Haut, Haare und Kosmetik
2. Herz, Kreislauf und Gefäße
3. Gehirn, Nerven, Sinne und Psyche
4. Atemwege, Allergien und Infekte
5. Verdauung, Leber und Nieren
6. Stoffwechsel, Hormone und Nährstoffe
7. Knochen, Gelenke und Rücken
8. Frauen- und Männergesundheit

### Bereinigung der Dubletten (25.10.)
- 8 ältere Seiten zum selben Thema liegen im Papierkorb: 3129, 3140, 3142, 3143, 3131, 3141, 3159 und 3161. Ihre alten URLs /…-erklaert/ liefern 404.
- Das Redirection-Plugin ist nicht aktiv.
- Wichtig: Vor dem Anlegen neuer ausführlicher Seiten immer wp_get_pages(parent=2822) prüfen.

## Textlinks aus Artikeln
- Auf Paket 1 (22.10.): 2426, 842, 727, 2427, 2106, 1387, 1627, 1710
- 25.10.:
  | Artikel | Ziel |
  |---|---|
  | 2365 | migraene |
  | 2428 | diabetes-typ-2 |
  | 2492 | arthrose |
  | 2491, 2493 | hyaluronsaeure |
  | 2342 | botulinumtoxin |
  | 2756 | wechseljahre |
  | 2742, 2744 | fettleber |
  | 2755 | haarausfall, erektile-dysfunktion |
  | 1710 | depression |
- 28.10.:
  | Artikel/Seite | Ziel |
  |---|---|
  | 2429, 2106 | hautkrebs |
  | 2745 | herzinfarkt, schlaganfall |
  | 2479 | herzinfarkt, schlaganfall |
  | 2350 | schlaganfall, parkinson |
  | 727, 753, 852 | zoeliakie |
  | Lexikon-Seite 3450 (rueckenschmerzen) | bandscheibenvorfall |
  | Lexikon-Seite 3439 (vorhofflimmern) | schlaganfall |
  | Lexikon-Seite 3049 (bluthochdruck) | herzinfarkt, schlaganfall |

## Rank Math
- SEO-Titel und Meta-Beschreibungen sind für 74 Artikel und alle ausführlichen Seiten gespeichert.
- Rank Math gibt im HTML-Head weiterhin keine Meta-Beschreibung aus. Das wurde am 28.10. erneut bestätigt: Die meta_description der neuen Seiten ist leer.

## Technik-Check (PageSpeed mobil, 23.10.)
| Seite | Performance |
|---|---|
| Startseite | 59 (LCP 9,5 s) |
| /medizin-lexikon/ | 80 |
| /medizin-lexikon/h/ | 82 |
| /medizin-lexikon/akne/ | 64 |

- /sitemap_index.xml liefert 404, /wp-sitemap.xml funktioniert.

## Offene Admin-Schritte (nur im WP-Backend möglich)
1. Rank Math: Einrichtungsassistent abschließen und Titel-/Meta-Ausgabe prüfen. Startseiten-Titel und -Beschreibung sowie das OG-Standardbild setzen.
2. Einstellungen › Permalinks einmal speichern. Danach muss /sitemap_index.xml erreichbar sein.
3. Sitemap in der Google Search Console einreichen.
4. Jetpack Boost: Critical CSS und „Defer non-essential JS“ aktivieren.
5. Supermetrics: GA4 und Search Console anmelden.
6. Optional: Das Redirection-Plugin aktivieren.
