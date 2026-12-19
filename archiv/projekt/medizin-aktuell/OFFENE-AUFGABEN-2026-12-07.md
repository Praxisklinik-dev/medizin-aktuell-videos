# Offene Aufgaben – Abgleich 07.12.2026 (Auftrag Dr. Atalay, 00:55), fortgeschrieben 12.12.2026

Abgleich aller Projekt-Dokumente: was besprochen, aber noch nicht umgesetzt war.

## Erledigt 12.12.2026 (Auftrag „alle ausstehenden Pläne zielführend optimieren“)
| Aufgabe | Ergebnis |
|---|---|
| Ladezeit/Handy: automatische Lexikon-Links | Header 2386, Skript `ma-lex-js`, Funktion `autolink`: Begriffe werden vorab auf solche gefiltert, die im Beitragstext vorkommen; erst dann wird der Suchausdruck gebaut. Gleiches Ergebnis, Rechenzeit im Test 188 → 11 ms (Desktop, 19.000 Begriffe) – auf dem Handy entfällt ein langer Block von schätzungsweise mehreren hundert ms. Undo: f1774d4488835f362e9bf9ec8c4a35fe und 0c76fc259fa961dfdf505342ddc074a8 (bis 15.12.). Der 1,15-MB-Index wird weiter einmal pro 7 Tage geladen (Leerlauf, nicht bei Datensparmodus/2G). |
| Gewinner-Seiten verlinken | Eingehend: Lp(a) ← Arteriosklerose 10937, Cholesterin 7071, Cholesterin 220 18890, LDL 140 17474; Fieber ← Erkältung oder Grippe 19089, Scharlach oder Mandelentzündung 22444; Hyaluron-Knie ← Hyaluronsäure 3447; Atherom ← Lipom 14480. Ausgehend: Weiterlesen-Box in Lp(a) 15443 und Hyaluron-Knie 2492. (Denervierung bereits 3× von Tennisellenbogen 1226 verlinkt; Arthrose 3435 → Hyaluron-Knie vorhanden; Furunkel → Atherom vorhanden.) |
| Skinbooster 6882 (Platz 12,7, 449 Einbl./Woche) | Vergleichstabelle Skinbooster/Filler/Biostimulatoren/Polynukleotide, Weiterlesen-Box, SEO-Titel „Skinbooster: Wirkung, Haltbarkeit, Risiken“ + Beschreibung |
| Leberwerte 7054 (644 Einbl./Woche, Platz 83) | Als Themen-Knoten ausgebaut: Tabelle verlinkt auf GPT erhöht, GGT erhöht, Bilirubin erhöht, AP; neue Box „Einzelne Leberwerte ausführlich“ (8 Links); Seitentitel „Leberwerte erhöht? GPT, GOT, Gamma-GT und AP einfach erklärt“ |
| Geprüft, schon gut | Daumenbasisfraktur 1128, Foucher 1101, Fingerbruch 1075 (FAQ vorhanden) |

## Erledigt 07.12.2026
| Aufgabe | Ergebnis |
|---|---|
| Einheitliche Titel der Vergleichsseiten | 56 Seiten mit individuellem Titel; URLs unverändert; tägliche Aufgabe trig_014ecWXuG3UDrsSYxaB7ceGA schreibt Titel individuell |
| ads.txt „nicht gefunden“ | Datei korrekt; Cache geleert; siehe ADSENSE-PRUEFUNG.md |
| EY-Quellenlink über google.com/url | 424 und 5105 direkt verlinkt |
| Lappenplastik-Grundlagen 1698 / 4745 | Kurzfassung, Risiken und Heilung, 4 FAQ, SEO |
| Laser-Pflege-Beitrag 21272 / 21275 | veröffentlicht, Fotos, Short eingebettet |

## Nächste Hebel (selbst machbar)
1. **Lexikon-Verlinkung auf Vollseiten umstellen (größter interner SEO-Hebel):** Die Abschnitte „Verwandte Begriffe“ der Begriffsseiten verlinken meist auf Anker der riesigen Buchstabenseiten (/medizin-lexikon/l/#leberzirrhose, 400–900 KB), obwohl es für viele Begriffe eine eigene Seite gibt. Vorschlag: einmaliger Batch-Lauf, der Anker-Links durch die Vollseite ersetzt, wo sie existiert (nur href ändern, nichts löschen). Deutsche Lexikonseiten stehen bei Google meist auf Platz 60–86 – bessere interne Verlinkung ist hier der wichtigste Baustein.
2. EN-Gegenstücke der Gewinner-Seiten ebenso verlinken.
3. Prüfen, ob Besucher zwei Einwilligungsfenster sehen (Google-CMP + Real Cookie Banner).
4. GSC-Nachkontrolle 16.12. (geplant, trig_01Ad2uev1B2t9mvJ2NDPUzpW).

## Braucht Freigabe von Dr. Atalay (Design – nur nach „Freigeben“)
- Kompakter Kopf beim Scrollen (Vorschlag 02.11.)
- Werte-Seiten: Einordnung auf einen Blick, Tabellen auf dem Handy (Vorschlag 30.11.)
- Beitragskarten im Raster (16.11.), Serien-Navigation (09.11.), Quiz-Auswertung (06.11.), Rubrikseiten-Kopf (06.11.)
- Seite „Unser Fachteam“ mit Autorenprofilen (nur mit ausdrücklicher Zustimmung jeder Person zu Name/Foto)

## Nur Dr. Atalay selbst
- Google Analytics: Bot-Traffic ausfiltern (Verwaltung → Datenstreams/Datenfilter; Singapur/China fallen auf)
- Stimmvorlage wählen (Datei „Stimmvergleich_Fassung_0-5“ im Chat)
- Instagram-Konto mit Metricool verbinden
- AdSense: ads.txt-Status beobachten
- juphora.com: Royal-MCP-Plugin + Connector einrichten
- OBANYAKI: Firmendaten nachreichen, sobald gegründet
