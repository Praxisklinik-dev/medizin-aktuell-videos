# KI-Schwerpunkt, Reihe „Zukunft der Medizin“, Startseiten-Slider – Stand 30.10.2026

Veröffentlichung der KI-Beiträge: täglich ein Beitrag um 08:00 Uhr deutscher Zeit. Die Website-Zeit ist UTC, im WordPress-Planer steht deshalb 07:00.
Kategorien: „KI in der Medizin“ (ID 362) und „Zukunft der Medizin“ (ID 363).

## 15 Beiträge KI in der Medizin
| ID | Slug | Thema | Veröffentlichung |
|---|---|---|---|
| 3754 | ki-in-der-medizin-2026 | Überblick (Hub) | 30.10. (online) |
| 3756 | ki-mammographie-screening | MASAI, PRAIM | 31.10. |
| 3760 | ki-chatbots-gesundheitsfragen | Chatbots, Oxford-Studie | 01.11. |
| 3757 | ki-hautkrebs-erkennung | Dermatologie, Apps | 02.11. |
| 3758 | ki-arztbrief-dokumentation | Ambient Scribes | 03.11. |
| 3766 | ki-kardiologie-ekg | EAGLE, Smartwatch | 04.11. |
| 3762 | ki-medikamentenentwicklung | AlphaFold, Rentosertib | 05.11. |
| 3767 | ki-darmspiegelung | CADe, Deskilling | 06.11. |
| 3772 | ki-medizin-risiken | Bias, Halluzinationen, Haftung | 07.11. |
| 3763 | ki-pathologie | Digitale Pathologie | 08.11. |
| 3769 | eu-ai-act-medizin | AI Act, MDR, Digital-Omnibus | 09.11. |
| 3773 | ki-augenheilkunde | IDx-DR, OCT | 10.11. |
| 3770 | gesundheitsdaten-ki-epa-ehds | ePA, GDNG, EHDS | 11.11. |
| 3774 | ki-chirurgie-operationsroboter | SRT-H, STAR | 12.11. |
| 3776 | ki-psychische-gesundheit | Therabot, DiGA | 13.11. |

Hinweis: Im Hub verlinkte KI-Beiträge zeigen bis zum jeweiligen Veröffentlichungstag eine 404-Seite (bis 13.11.).
Nach Erscheinen von ki-augenheilkunde (10.11.) kann im ER-100-Artikel (2741) ein Link darauf ergänzt werden.

## Reihe „Zukunft der Medizin“ (Klassiker) – komplett veröffentlicht am 30.10.2026
| ID | Slug | Horizont |
|---|---|---|
| 4328 | zukunft-der-medizin-5-jahre | 2031 |
| 4329 | zukunft-der-medizin-10-jahre | 2036 |
| 4330 | zukunft-der-medizin-15-jahre | 2041 |
| 4331 | zukunft-der-medizin-25-jahre | 2051 |
| 4332 | zukunft-der-medizin-50-jahre | 2076 |
| 4334 | zukunft-der-medizin-100-jahre | 2126 |

Jeder Teil enthält diese Bausteine:
- Navigationsbox div.ma-serie, die alle Teile verlinkt,
- eine Liste „Woran wir merken …“ (Indikatoren),
- einen Abschnitt „Aktualisierungen“ mit Änderungsprotokoll,
- Quellen.

Update-Vorgehen (halbjährlich, April/Oktober):
1. Die Indikatoren prüfen.
2. Aussagen und Quellen aktualisieren.
3. „Stand dieser Fassung“ ändern und eine Zeile unter „Aktualisierungen“ ergänzen.
4. Das Änderungsdatum aktualisieren.
5. Den Zielhorizont jährlich nachziehen.

## Startseiten-Slider „Themenreihen“
- Ort: Startseiten-Vorlage (wp_template „home“, Post-ID 2378), wp:html-Block direkt nach der H1, vor dem Aufmacher.
- Aufbau: section.ma-reihen > div.ma-reihen-track > article.ma-reihe (eine Folie je Reihe). Die Punkte-Navigation erzeugt das JavaScript automatisch.
- Aktuelle Folien:
  1. Zukunft der Medizin (dunkel, mit klickbarer Zeitachse 2031–2126)
  2. KI in der Medizin
  3. Medizin-Lexikon (mit Suchfeld, das auf /medizin-lexikon/?q= führt)
- Neue Reihe hinzufügen: einen weiteren article.ma-reihe-Block mit eigener Zusatzklasse in den Track einfügen. CSS und JS (#ma-reihen-css, #ma-reihen-js) stehen im selben Block.
- Verhalten: Autoplay alle 8 s; pausiert bei Hover und Fokus; kein Autoplay bei „reduzierter Bewegung“. Keine externen Skripte oder Schriften (DSGVO).

## Top-5-Artikel überarbeitet (30.10.2026, meistgelesen laut GA4)
- 1128 frakturversorgung-am-daumengrundglied:
  - neu als „Daumenbasisfrakturen: Bennett, Rolando, Winterstein“,
  - Fremdbilder (adobeindd.com) und DocCheck-Links entfernt.
- 1168 denervierung-nach-wilhelm:
  - 10-Punkte-Tabelle eingebaut, S2k-Leitlinie 2019 berücksichtigt, Hand-Clinics-Review 2026,
  - Fremdbild (arthrowl.de) entfernt.
- 2741 ER-100 (Zell-Verjüngung am Auge): erweitert um Hintergrund, Erkrankungen, Risiken und FAQ.
- 1101 foucher-lappen:
  - fachlich korrigiert (Insellappen an der A. metacarpalis dorsalis I; Foucher & Braun, 1979),
  - erfundene Literaturangaben und Fremdbilder entfernt.
- 727 zoeliakie-und-ernaehrung:
  - Grenzwert korrigiert (20 mg/kg), Hafer korrigiert, Beikost nach ESPGHAN 2016, Forschung 2026 (ZED1227),
  - unmarkierte Shop-Links entfernt.
- Gemeinsame Bausteine in allen fünf:
  - Kästen div.ma-kasten („Auf einen Blick“) und div.ma-weiterlesen,
  - Abschnitt „Häufige Fragen“,
  - neue Rank-Math-Meta.
- Styling der Kästen: im Zusatz-CSS des Themes (Customizer, Post 2465).
- Verlinkung als Hebel:
  - Lexikon-Einträge Bennett-Fraktur, Rolando-Fraktur, Reprogrammierung (partielle), Zöliakie, Glutenfreie Ernährung, Gluten, Glaukom, Epigenetik und Tennisarm haben „Mehr dazu“-Links auf die Artikel.
  - Weiterlesen-Blöcke stehen in den Artikeln 753, 1075, 1698 und 1741.
