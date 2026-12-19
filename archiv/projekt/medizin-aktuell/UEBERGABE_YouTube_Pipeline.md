# Übergabe: Medizin Aktuell (medizin-aktuell.eu) & YouTube-Kanal @medizin-aktuell
Stand: 01.11.2026, 12:40 Uhr – zum Einfügen in ein eigenes Projekt „Medizin Aktuell“

---

## 1. Grundsätze und Vorgaben von Görkem

**Positionierung und Ziele**
- Medizin Aktuell ist ein eigenes Unterfangen neben der Juphora Holding, als Medienunternehmen mit Gewinnziel. Juphora, Medizin Aktuell und Eczanem sollen sich gegenseitig stützen.
- Domains: medizin-aktuell.eu (Hauptdomain, GoDaddy Managed WordPress) und medizin-aktuell.com.
- Zielgruppe ist Europa und weltweit. Ab November 2026 ist Medizin Aktuell ein internationaler Publisher (DE + EN) für Website und YouTube.
- Erlösziel: zunächst einige tausend Euro pro Woche, später pro Tag.
- Strategie: zuerst Reichweite und Werbeeinnahmen über AdSense und YouTube aufbauen, danach den Juphora-Shop mit diesem Publikum betreiben. Nicht umgekehrt.
- Herausgeber ist ein Fachärzteteam unter Görkems Leitung. Das Impressum nennt die Praxisadresse am Neumarkt in Köln, ohne „Juphora Praxisklinik“.
- Budget: nur das Nötigste, kostenlose Lösungen bevorzugen.
- Potenzielle Werbekunden sind Pharma- und Medizinproduktefirmen (z. B. Boehringer Ingelheim, Pfizer, Eli Lilly). Werbemittel sollen hochwertig wirken.

**Inhaltsregeln**
- Jeder Beitrag erscheint gleichzeitig auf Deutsch und Englisch. Die englische Fassung wird direkt mitveröffentlicht.
- Unter jedem Artikel stehen Quellen.
- Keine Zeile „Medizinisch geprüft von …“.
- Eigene Werbung (z. B. WUNDREPAIR) wird als „Anzeige“ gekennzeichnet.
- Keine Heilversprechen bei Kosmetik.
- Alle Inhalte werden vor der Veröffentlichung inhaltlich geprüft.
- Alles wird laufend aktualisiert und verbessert, auch bestehende Inhalte.
- Geplante Reihen: „Zukunft der Medizin“ (5/10/15/25/50/100 Jahre) als regelmäßig aktualisierter Klassiker, dazu ein Schwerpunkt „KI in der Medizin“.

**Design**
- Website: modern-klinisch, Babyblau dominierend, hochwertig („schick und teuer“).
- Videos: farbig, aber seriös und modern, nicht zu bunt. Sehr detaillierte, professionelle Grafiken (einfache Symbolgrafiken abgelehnt), möglichst realistisch.

**YouTube**
- Der Kanal **@medizin-aktuell** gehört zum Google-Konto **praxisklinik@dratalay.de**.
- Konzept: Wissenschaftsmagazin im Stil von „nano“ (3sat/arte), seriös und mit KI produziert.
- Motto: „Wissenswertes aus der Welt der Medizin, Forschung und Technologie“.
- Das Kürzel „MA“ wird auf YouTube nicht verwendet (nur als Favicon).
- Jeder Short:
  - bekommt eigene Musik
  - hat **englische Untertitel** (.srt, nicht eingebrannt) und einen englischen Titel und Text
  - wird mit dem zugehörigen Beitrag verlinkt, in beide Richtungen
- Sprecherstimme mit möglichst menschlicher Aussprache und Betonung.
- Görkem tritt erst nach Abschluss von Phase 1 selbst auf. Geplant ist ein **KI-Avatar** von ihm (HeyGen/Synthesia), dafür braucht es ein 2–3-minütiges Video ohne Brille. Pflicht: YouTube-Kennzeichnung „verändert/synthetisch“ und im Video der Hinweis „KI-generierter Avatar“.

**Fortschrittsberichte**
- Stündlich, mit Diagrammen zu Besuchern (GA4) und Einnahmen nach Quelle (AdSense, YouTube, Shop).
- Solange es keine echten Einnahmen gibt, zeigt das Einnahmen-Diagramm ein Szenario.

---

## 2. Technik medizin-aktuell.eu

- **WordPress-Grundlagen:**
  - Theme: Lancr (Block-Theme).
  - Design im Header-Template, Stilblock „ma-design“, plus Zusatz-CSS.
  - Startseite = neueste Beiträge.
- **Connector:** „Medizin Aktuell“ (Royal MCP) in claude.ai.
  - Plugins können darüber nicht installiert werden.
  - Optionen sind nur lesbar, wenn sie auf der Allowlist stehen.
- **Zweisprachigkeit mit Polylang (kostenlos):**
  - Sprach-Term de = 364 (Standard), en = 367.
  - Code-Snippet „Polylang-Brücke“ (ID 5, aktiv), gesteuert über die Meta-Felder `ma_lang` und `ma_translation_of`.
- **Rezept für eine neue EN-Fassung:**
  1. Am DE-Original `ma_lang=de` setzen.
  2. EN-Beitrag anlegen.
  3. Am EN-Beitrag `ma_lang=en` setzen.
  4. `ma_translation_of=<DE-ID>` setzen. Kategorien werden dabei automatisch gemappt.
  5. `rank_math_title` und `rank_math_description` setzen.
  - Falls die Verknüpfung fehlschlägt: `ma_translation_of` auf 0 und wieder auf die ID setzen.
- **Übersetzungsstand:** 210 Elemente sind auf Englisch übersetzt und verknüpft. EN-Kategorien haben die IDs 728–780. Die temporäre Kategorie 726 „EN-Import (temporär)“ kann gelöscht werden.
- **Zuordnung DE → EN (Auszug):**

| Thema | DE | EN |
|---|---|---|
| 2031 | 4328 | 4830 |
| Mammographie | 3756 | 4787 |
| ChatGPT | 3760 | 4782 |
| KI schreibt mit | 3758 | 4775 |
| EKG | 3766 | 4770 |
| Medikamente | 3762 | 4771 |
| Darmspiegelung | 3767 | 4769 |
| Hautkrebs | 3757 | 4759 |
| Pathologie | 3763 | 4737 |
| Augen | 3773 | 4757 |
| 2036 | 4329 | 4817 |
| 2041 | 4330 | 4818 |
| Cholesterin | 2745 | 4706 |
| Krafttraining | 2483 | 4720 |
| Filler-Notfall | 2493 | 4753 |
| Kortison | 2426 | 4672 |
| Süßstoffe | 2430 | 4663 |
| Rotes Fleisch | 2428 | 4665 |
| Semaglutid | 2746 | 4671 |
| Plasmaaustausch | 2754 | 4687 |
| Senolytika | 2756 | 4697 |

- **Video-Einbettung in Beiträgen:** ein Block „Video zum Beitrag“ / „Video on this article“ direkt vor `<h3>Quellen</h3>` bzw. `<h3>Sources</h3>`. Er enthält ein youtube-nocookie-iframe (9:16, max. 340 px) und die Links „Auf YouTube ansehen“ und „Kanal abonnieren“.
  - Bereits eingebettet: 4328/4830, 3756/4787, 3760/4782, 3758/4775, 3766/4770, 3762/4771, 3767/4769.
- **Rank Math:**
  - Die Meta-Beschreibung der Startseite fehlt noch. Görkem trägt sie ein unter Rank Math › Titel & Meta › Startseite; die englische Fassung über Sprachen › Übersetzungen.
    - DE: „Medizin Aktuell: verständliche Medizin-News von Fachärzten – Studien, Therapien, Ästhetik, Ernährung und KI in der Medizin. Mit Quellen, unabhängig und aktuell.“
    - EN: „Medizin Aktuell: clear medical news from specialist physicians – studies, treatments, aesthetics, nutrition and AI in medicine. Sourced, independent and up to date.“
  - Tipp: Unter Royal MCP › Allowlisted plugin options den Eintrag `rank-math-options-titles` freigeben. Dann kann Claude das künftig selbst setzen.
  - Noch offen: Rank-Math-Wizard, Sitemap/Schema, Search Console.

---

## 3. Werbung und Statistik

- **AdSense:**
  - Konto ca-pub-7971040712787115 (Land Deutschland).
  - Website-Status: „Wird vorbereitet“, ads.txt „Autorisiert“.
  - Automatische Anzeigen und automatische Optimierung sind aktiviert.
  - Die DSGVO-Einwilligungsnachricht (DE + EN) ist **veröffentlicht**.
  - AMP-Anzeigen sind ohne Nutzen, weil die Seite keine AMP-Seiten hat.
  - Es fehlt nur noch die Freigabe der Website durch Google.
- **GA4:** über Supermetrics (Datenquelle GAWA), Konto 379954884. Abfragefelder: date, totalUsers, screenPageViews.
- **Besucher-Stand:**

| Datum | Nutzer | Seitenaufrufe |
|---|---|---|
| 26.10. | 1 | 1 |
| 27.10. | 3 | 3 |
| 28.10. | 3 | 4 |
| 29.10. | 2 | 2 |
| 30.10. | 2 | 14 |
| 31.10. | 15 | 33 |

- **Metricool:**
  - Marke 7786103 (Konto praxisklinik@dratalay.de), nur YouTube verbunden.
  - YouTube-Metriken: YTEV01–05.
  - TikTok, Instagram, Facebook und Google Drive sind noch nicht verbunden.

---

## 4. YouTube-Stand

**Online seit 31.10.2026 (8 Shorts):**

| YouTube-ID | Short |
|---|---|
| JNxxc8zZxSU | Medizin 2031 |
| P_o69w47L4U | Mammographie |
| dKObFQy8f44 | ChatGPT |
| Eu7rPH-mZFQ | KI hört mit |
| iVfDYVimeVE | EKG |
| 00yXBBJCV18 | Medikamente |
| lhwI83duuSw | Darmspiegelung |

Die 8 enthält zusätzlich die frühere Version eines Hautkrebs-Shorts, falls dieser online ist.

**Eingeplant in Metricool (alte Version, Austausch gegen v2 geplant):**

| Datum | Short | Metricool-UUID |
|---|---|---|
| Mo 02.11., 07:30 | Hautkrebs | 2948357202776444593 |
| Di 03.11., 18:00 | Krafttraining | 1171951876214509355 |
| Mi 04.11., 18:00 | Cholesterin | -960871898388282058 |
| Do 05.11., 18:00 | Medizin 2036 | -149805979544435463 |
| Fr 06.11., 18:00 | Medizin 2041 | 7850666637857933074 |
| So 08.11., 18:00 | Pathologie | -4786909590984635396 |
| Di 10.11., 18:00 | Augen | 5202792548103702409 |

Alle verlinken in der Beschreibung auf den DE- und den EN-Beitrag (`?p=ID`).

**Upload-Weg:** Görkem lädt die MP4-Dateien unter medizin-aktuell.eu/wp-admin/media-new.php in die Mediathek. Claude plant sie dann über Metricool mit der Mediathek-URL ein. Untertitel (.srt) lädt Görkem in YouTube Studio im Browser hoch, mit eingeschalteter „Desktopwebsite“.

**Neue Videoproduktion v2 (fertig, Freigabe durch Görkem ausstehend):**
- Detaillierte animierte Grafiken (HTML/SVG, gerendert mit Chromium).
- Deutsche Sprecherstimme (Piper „Thorsten high“, lokal).
- Karaoke-Untertitel, .de.srt und .en.srt, Lautheit −14 LUFS.
- Pilot: **short_filler_notfall_v2.mp4** (57 s).
- Woche 2 (v2):

| Geplanter Termin | Short |
|---|---|
| Sa 07.11. | Filler-Notfall |
| Mo 09.11. | Kortison in Cremes |
| Mi 11.11. | Süßstoffe |
| Do 12.11. | Rotes Fleisch und Diabetes |
| Fr 13.11. | Semaglutid |
| Sa 14.11. | Plasmaaustausch |
| So 15.11. | Senolytika |

Alle um 18:00.
- Woche 1 (v2): Hautkrebs, Krafttraining, Cholesterin, Medizin 2036, Medizin 2041, Pathologie, Augen.
- Aussprache noch prüfen: VERVE-102, Casgevy, CRISPR, Lecanemab, Hyaluronidase, Clobetasol, Neu5Gc.
- **WICHTIG:** Die Videodateien liegen nur im Arbeitsbereich dieser Sitzung. Bitte alle v2-Videos herunterladen bzw. in die Mediathek hochladen, bevor die Sitzung endet.
- Die 4 doppelten Uploads in der Mediathek (short_ki_ekg, short_ki_chatbots, short_ki_darmspiegelung, short_medizin_2031 vom 01.11.) sind ungenutzt und können gelöscht werden.

---

## 5. Offene Punkte

**Görkem**
1. Den Pilot-Short mit Ton anhören und freigeben (Aussprache).
2. Die v2-Videos in die Mediathek hochladen. Die eingeplanten Woche-1-Shorts tauscht Claude danach in Metricool aus.
3. Nach Austausch und Veröffentlichung der Neuversionen die alten Shorts in YouTube Studio auf „Privat“ stellen.
4. Die Meta-Beschreibung der Startseite in Rank Math eintragen.
5. Für den KI-Avatar ein 2–3-minütiges Video aufnehmen.
6. Weitere Netzwerke in Metricool verbinden: TikTok, Instagram, Facebook und Google Drive.

**Claude**
1. Neu veröffentlichte Shorts in den DE- und EN-Beitrag einbetten.
2. Die Woche-1-Einplanungen in Metricool gegen die v2-Versionen austauschen.
3. Woche 2 einplanen.
4. Lexikon-Übersicht (2822) und A–Z-Seiten ins Englische übersetzen.
5. Die temporäre Kategorie 726 löschen.
6. Rank Math einrichten (Wizard, Sitemap/Schema, Search Console).
7. Die WUNDREPAIR-Anzeige (Entwurf 4648) braucht ein Beitragsbild und Görkems Freigabe.

---

## 6. Zugehörige Projekt-Dokumente (liegen noch im Holding-Projekt)

- `medizin-lexikon/…` (Daten, Tiefe, SEO, Artikel)
- `medizin-lexikon/ZWEISPRACHIG-DE-EN.md`
- `medizin-lexikon/artikel/REICHWEITE-ADSENSE-YOUTUBE.md`
- `medizin-lexikon/artikel/KI-UND-ZUKUNFT-REIHE.md`

Diese Dokumente gehören inhaltlich zu Medizin Aktuell und sollten in das neue Projekt umziehen.
