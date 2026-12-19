# Design-Vorschläge medizin-aktuell.eu – Protokoll

Zweck: Alle 6 Stunden ein konkreter Vorschlag, um die Anmutung der Seite zu verbessern. Vorschläge werden NICHT ohne Freigabe von Dr. Atalay umgesetzt. Varianten nebeneinander zeigen, nichts löschen.

## Designsystem (Stand 02.11.2026)
- Theme Lancr (Block-Theme). Zentrales CSS im Header-Template-Part (Post-ID 2386, Stilblock „ma-design“, Variablen --ma-*) + Zusatz-CSS (Customizer, Post 2465) + Stilblock „ma-tools-search“ im Header.
- Farben: --ma-bg #F3F8FC, --ma-ink #0B2236, --ma-slate #4C6478, --ma-cobalt #1A74B8, --ma-sky #2E9BE0, --ma-night #0A2A45, --ma-baby #8FD6FF, --ma-hair #DCEAF5, Icon-Dunkelblau #0F4C7E.
- Schrift: Sora (Display, lokal, keine Google-Server) + Lato (Text).
- Kopf: Logo + Untertitel zentriert; Menü mit 7 Rubriken (Dropdowns), „Aktuelles“ mit Live-Puls; Werkzeugleiste (Suche hervorgehoben, Medizin-Lexikon, Quiz).
- Startseite: Themen-Slider „Die Zukunft der Medizin“, Aufmacher Bild/Text, Kartenraster, Seitenleiste.
- Unterseiten: Artikel (weiße Karte, Hero 21:9), Lexikon-Portal + Buchstabenseiten, Quiz.
- Fuß (ab 03.11.2026): Template-Part lancr//footer (Post 2388), 4-Spalten-Raster .ma-fgrid (Marke + YouTube-Abo + English edition | Rubriken | Wissen | Über uns), Basiszeile mit Hinweis, Impressum, Datenschutz, © 2026; Stilblock „ma-footer-style“, EN-Beschriftungen per Skript „ma-foot-js“.

## Bekannte offene Punkte
- Fester Kopf ist hoch (Logo + Menü + Werkzeugleiste) und verdeckt beim Scrollen Überschriften → kompakter Kopf beim Scrollen (vorgeschlagen 02.11.2026, siehe unten).
- Video-Einbettungen (Shorts) einheitlich gestalten.
- Fußbereich: erledigt 03.11.2026 (siehe Protokoll).
- Rubrik-/Schlagwortseiten: Kopf zeigt nur den Titel; /tag/crispr-cas9/ unter den Top-5 (7 Tage) → Vorschlag 06.11.2026.
- Suchergebnisseite: 2.-häufigste Seite (GA4 7 Tage), mischt DE/EN, kein Suchfeld → Vorschlag 05.11.2026 Abend.
- Messung: Supermetrics-Testphase ist am 05.11.2026 abgelaufen (Fehler TRIAL_EXPIRED, geprüft 06.11.2026) → Bericht nutzt MonsterInsights-Übersicht (GA4-Property 379954884; Top-Seiten-Bericht nur in Pro). MonsterInsights-Übersicht funktioniert (06.11.2026).
- YouTube: Shorts-Serien auf dem Kanal nicht als Playlists sichtbar → Vorschlag 06.11.2026 Mittag.
- Quiz-Auswertung: nur Tabelle, kein Teilen, kein nächster Schritt (/medizin-quiz/ in den Top-5, 7 Tage) → Vorschlag 06.11.2026 Abend.
- Metricool: Facebook (Reels) seit 06.11.2026 verbunden – Shorts laufen jetzt auf YouTube + Facebook; Instagram noch nicht verbunden.
- Facebook: Link-Beiträge bringen echte Besucher (06.11.: 15 Sitzungen über facebook.com/m.facebook.com, v. a. Beitrag „Medizin 2041“), Reels nur 2 Aufrufe → Vorschlag 07.11.2026 Abend.
- Serien-Beiträge (Laser 1–5, Laser & KI 1–4, Zukunft der Medizin): Serie nur als Linkzeile am Ende, Facebook-Besucher springen nach einem Teil ab (Absprung 82 %) → Vorschlag 09.11.2026.
- Search Console: viele Zahlen-Suchanfragen zu Messwerten (Blutdruck „133/51“, „120/52 meaning“, „13 8“, BMI „173 cm 70 kg“, HbA1c „54 mmol“) ohne passende Zielseite → Vorschlag 12.11.2026.
- Beitragskarten im Raster: Kommaliste aller Rubriken, Lücken bei Beiträgen ohne Titelbild, Handy sehr lange Scrollstrecke → Vorschlag 16.11.2026.
- Laborwerte: über 12 einzelne Werte-Seiten, aber keine gemeinsame Übersicht; Lp(a)-Seite ist drittstärkste Seite (7 Tage bis 25.11.: 18 Sitzungen) → Vorschlag 26.11.2026.
- Lexikon-Portal /medizin-lexikon/: meistbesuchte Seite (7 Tage bis 22.11.: 34 Sitzungen), aber „Ausführlich erklärt“ = 203 Links als Aufzählungswand (≈ 6.200 px), kleine A–Z-Kästchen, kein „Häufig gesucht“ → Vorschlag 23.11.2026.

- Werte-/Antwort-Seiten (z. B. /cholesterin-220/, /ldl-140/, /crp-10/, /blutdruck-100-60/, /puls-100-in-ruhe/): „Kurz gesagt“ nur als Fließtext, Einordnung nicht auf einen Blick sichtbar, Standard-Tabellen auf dem Handy abgeschnitten (horizontales Scrollen) → Vorschlag 30.11.2026.
- Info-Bausteine ma-warn/ma-faq (auf allen Begriffs-, Antwort-, Mythos- und neuen Beiträgen, mehrere Hundert Seiten): Warnkasten komplett rosa mit Versal-Mini-Titel, Notfallsatz als langer roter Fettdruck, Nummern 112/116 117 nicht antippbar; FAQ-Kopf 0,78rem-Versalien, kleines „+“ → Vorschlag 07.12.2026.
- Lp(a)-Beitrag 15443/15449: stärkste Inhaltsseite (7 Tage bis 09.12.: 57 Sitzungen, fast so viel wie die Startseite mit 60), aber keine Folgeseiten für die typischen Anschlussfragen („Lp(a) erhöht – was tun?“, „mg/dl oder nmol/l?“) → Vorschlag 10.12.2026.
- Baustein „Auf einen Blick“ (ma-kasten, Pflicht auf allen neuen/vertieften Seiten) wirkt als blasser Mist-Kasten mit enger Aufzählung; Vergleichstabellen der Antwort-Seiten „X oder Y?“ (Standard-Tabelle mit Gitterlinien) werden auf dem Handy rechts abgeschnitten und müssen seitlich gewischt werden (Zusatz-CSS 2465: `table{display:block;overflow-x:auto}`) → Vorschlag 14.12.2026.

## Protokoll
| Datum | Art | Thema | Status |
|---|---|---|---|
| 01.11.2026 | Design | Lexikon-/Quiz-Icons, Werkzeugleiste (Variante D), neue Rubriken, Aktuelles-Puls, Suche hervorgehoben | umgesetzt |
| 02.11.2026 | Design | Kompakter Kopf beim Scrollen (Desktop einzeilig 62 px, Handy schlanke Leiste 56 px, Lesefortschritt, Anker-Abstand) | vorgeschlagen |
| 03.11.2026 | Design | Fußbereich als Navigations- und Abo-Zentrale (4 Spalten, YouTube-Abo, Lexikon/Quiz, EN-Link, bessere Kontraste) | freigegeben 03.11. 16:46 – umgesetzt 03.11.2026 (Footer 2388; Undo-Token 533a9ac47c893401d95f79961a0ff0f4 bis 06.11.; geprüft Start, /en/, Lexikon) |
| 04.11.2026 | Design | Sprachwechsler DE/EN mit Flaggen in der Werkzeugleiste (auf Wunsch Dr. Atalay) – Header 2386, Markup nav.ma-lang, Stil „ma-lang-css“, Skript „ma-lang-js“ (Ziel: Übersetzung laut hreflang, sonst Lexikon-/Quiz-/Kategorie-Zuordnung, sonst Startseite der anderen Sprache; Handy nur Flaggen) | umgesetzt 04.11.2026 |
| 03.11.2026 | Wachstum | Indexierung beschleunigen: Search Console (Site Kit) + Sitemap, IndexNow (Rank Math), Bing Webmaster Tools | weitgehend umgesetzt (05.11.2026): Search Console über Site Kit verbunden (sc-domain:medizin-aktuell.eu), Sitemap sitemap_index.xml eingereicht 01.11., zuletzt gelesen 03.11., Status erfolgreich; Rank Math Instant Indexing/IndexNow aktiv (Beiträge + Seiten). Bing Webmaster Tools eingerichtet (05.11.2026, Dr. Atalay). GSC-Abdeckung (Stand 23.10.): 226 indexiert; 262 noindex gewollt (Tags, Anhänge, Autor, Suche, leere Rubriken); 136 gecrawlt-nicht-indexiert; 66 × 404 = nur Jetpack-Teilen-Links ?share=twitter (harmlos; Empfehlung robots.txt „Disallow: /*?share=“ über Rank Math, Dr. Atalay) – umgesetzt |
| 05.11.2026 | Wachstum | Shorts zusätzlich als Instagram Reels + Facebook Reels (+ optional TikTok) über Metricool – 1 Video, 3–4 Kanäle; eigene kurze Begleittexte je Netzwerk | vorgeschlagen |
| 05.11.2026 | Design | Artikel-Typografie & automatisches Inhaltsverzeichnis (17→18 px, Zeilenlänge 68 Zeichen, Silbentrennung, h2-Akzentlinie, „Inhalt“ mit Sprungmarken + Lesezeit, Handy eingeklappt) | vorgeschlagen |
| 05.11.2026 | Design | Suchergebnisseite als „Wissens-Suche“ (großes Suchfeld, Trefferzahl, Filter Lexikon/Beiträge/Rechner, Trefferliste mit Typ-Plakette und markiertem Suchbegriff, DE/EN getrennt, „Häufig gesucht“) | vorgeschlagen |
| 06.11.2026 | Design | Rubrik- und Themenköpfe (Kategorie-/Schlagwortseiten): Brotkrumen, Icon-Kachel + Kicker „Rubrik“/„Thema“, Beschreibung, Beitragszahl + „zuletzt aktualisiert“, Unterrubrik-Chips, Kasten „Wissen zum Thema“ (Lexikon, Quiz, Shorts); Handy kompakt | vorgeschlagen |
| 06.11.2026 | Wachstum | YouTube-Kanal als Schaufenster: 6 Serien-Playlists, Kanalprofil mit 4 Links (UTM), Startseiten-Regale + Begrüßungsvideo, erster Kommentar je Short mit Serienhinweis + Frage (Metricool) | vorgeschlagen |
| 06.11.2026 | Design | Quiz-Auswertung als teilbare Ergebnis-Karte (Ring + Einordnung, „Ergebnis teilen“ per Web Share/Link mit UTM, „Schwächstes Fach üben“, Fächer-Balken, Kasten „Weiterlernen“ Lexikon/Shorts, Wiederholungsliste eingeklappt) | vorgeschlagen |
| 07.11.2026 | Wachstum | Facebook-Link-Beitrag des Tages (Mo–Sa 12:00 über Metricool, DE-Link mit UTM, Hook + 2 Kernsätze + Frage; Reihenfolge nach Search-Console-Kandidaten und Reichweite; Reels bleiben zusätzlich) | vorgeschlagen |
| 09.11.2026 | Design | Serien-Navigation: Serien-Leiste „Teil 2 von 5“ mit Fortschritt über dem Titel, „Nächster Teil“-Karte mit Bild + Lesezeit am Ende, nummerierte Teile-Liste („Sie lesen“/„✓ gelesen“), Weiterlesen-Chips; automatisch per Serien-Schlagwort, DE/EN | vorgeschlagen |
| 12.11.2026 | Wachstum | Werte-Deuter Blutdruck DE/EN: Hub-Seite „Blutdruckwerte richtig deuten“ mit Eingabefeld (auch Schreibweise 13/8 cmHg), Einordnung nach ESC 2024, Tabelle häufiger Wertepaare, Abschnitte zu weiter Blutdruckamplitude und isoliert niedrigem unterem Wert; danach gleiches Muster für BMI und HbA1c | vorgeschlagen |
| 16.11.2026 | Design | Beitragskarten (Startseite/Archive): eine Rubrik-Plakette statt Kommaliste, NEU-Marke, Bild-Ersatz ohne Titelbild, Fußzeile Datum · Lesezeit · Weiterlesen, ganze Karte klickbar, Handy kompakte Liste (104-px-Bildstreifen) | vorgeschlagen |
| 19.11.2026 | Wachstum | Werte-Seite „Körpertemperatur-Tabelle: Ab wann ist es Fieber?“ DE/EN (°C/°F-Tabelle 35,0–42,0, Einordnung Erwachsene/Kinder nach NICE NG143, FAQ zu 37,2 / 39 / 40,5 °C, Links Fieber/Fieberkrampf/Sepsis) – Muster Blutdruck-Tabelle 14952/14953 | vorgeschlagen |
| 23.11.2026 | Design | Lexikon-Portal als Wissens-Startseite: Night-Kopf mit großer Suche, „Häufig gesucht“-Chips, Kennzahlen (19.249 Begriffe · 203 ausführlich), haftende A–Z-Leiste (38–40 px), „Ausführlich erklärt“ als 11 Themenkacheln mit 4 Links + „Alle anzeigen“ (Handy Akkordeon), Kästen „Werte nachschlagen“ + „Wissen testen“ | vorgeschlagen |
| 26.11.2026 | Wachstum | Laborwerte-Hub DE/EN „Blutwerte verstehen: Laborwerte-Tabelle A–Z“ – eine Übersichtsseite mit Kurz-Normbereichen und Links auf alle vorhandenen Laborwert-Seiten (Lp(a), LDL, Cholesterin, Triglyzeride, HbA1c, Ferritin, Albumin, Leberwerte, eGFR, PTT …), nach Organ gruppiert; Rücklinks von jeder Werte-Seite | vorgeschlagen |
| 30.11.2026 | Design | Werte-Seiten (Antwort-Seiten „<Wert> – ist das normal?“, Blutdruck-/Puls-/Laborwert-Seiten): Night-Antwortkarte „Ihr Wert eingeordnet“ mit großem Wert + Einheit/Umrechnung, Kategorie-Plakette, Einordnungs-Skala mit Markierung (Text + Farbe), Leitlinien-Nennung; Bereichstabellen mit hervorgehobener Zeile „← Ihr Wert“, Handy als gestapelte Karten; Chips „Andere Werte nachschlagen“ | vorgeschlagen |
| 03.12.2026 | Wachstum | Blutdruck-„100er-Reihe“ DE/EN: bestehende Antwort-Seiten 17475/17491 (Blutdruck 100/60) zur Wertetabelle 100/50–100/70 ausbauen (Sprungmarken je Wertepaar, Abschnitt Frauen/Männer, FAQ zu 100/52, 100/54, 100/62, 100/64; Titel/Meta auf „100/60 blood pressure chart“) – Suchcluster aus der Search Console | vorgeschlagen |
| 07.12.2026 | Design | Info-Bausteine „Wann zum Arzt?“ (ma-warn) + „Häufige Fragen“ (ma-faq): Warnkasten weiß mit Icon-Kopf und Ring-Markern, roter Notfall-Streifen mit 112-Plakette und anklickbaren Nummern (tel:112, tel:116117), FAQ als Akkordeon mit Fragenzahl, „Alle aufklappen“, 56-px-Zeilen, Chevron, Handy randlos | vorgeschlagen |
| 10.12.2026 | Wachstum | Lp(a)-Themencluster DE/EN rund um die stärkste Inhaltsseite 15443/15449: 2 neue Antwort-Seiten-Paare „Lp(a) erhöht – was tun?“ und „Lp(a)-Werte-Tabelle: mg/dl oder nmol/l?“, Mythos-Check „Lässt sich Lp(a) durch Ernährung senken?“, Querverlinkung (Auch-interessant-Links, Chips auf LDL-/Cholesterin-Seiten), Facebook-Link-Beitrag | vorgeschlagen |
| 14.12.2026 | Design | Baustein „Auf einen Blick“ (ma-kasten) als Merkkarte (Mist-Kopf mit Häkchen-Kachel, Ring-Marker, Trennlinien, 16-px-Text) + Vergleichstabellen „X oder Y?“ als ruhige Tabelle mit Night-Kopf und Zebra-Zeilen, auf dem Handy als gestapelte Karten je Merkmal (kein seitliches Wischen) | vorgeschlagen |
| 17.12.2026 | Wachstum | Vollständige Search-Console-Daten für alle SEO-Läufe: wöchentlicher kostenloser GSC-Export (Suchanfragen + Seiten, 28 Tage, bis 1.000 Zeilen) durch Dr. Atalay ins Projekt; SEO-Läufe arbeiten danach nach Impressionen statt nach dem alphabetischen 30-Zeilen-Ausschnitt des MonsterInsights-Tools | vorgeschlagen |

---

## Entwurf 02.11.2026 – Kompakter Kopf beim Scrollen

**Ist-Stand (gelesen 02.11.2026):** Kopf `header.wp-block-template-part` ist auf Desktop `position:sticky` und nach Zusatz-CSS ca. 200 px hoch (Wortmarke + Untertitel, Menüzeile, Werkzeugleiste mit 42-px-Suchfeld, Puls-Linie). Ab ≤ 781 px `position:relative` – der Kopf scrollt komplett weg, Menü und Suche sind erst wieder ganz oben erreichbar. Lexikon-Anker nutzen `scroll-margin-top:160px`, Artikel-Zwischenüberschriften haben keinen Abstand und landen beim Sprung unter dem Kopf.

**Idee:** Nach ca. 140 px Scrollen wechselt der Kopf in eine ruhige, einzeilige Glasleiste: kleine Wortmarke links, Rubriken mittig, rechts Lupen-Knopf und „Lexikon“. Untertitel, Puls-Linie und großes Suchfeld blenden aus. Auf dem Handy bleibt eine 56-px-Leiste mit Wortmarke, Lupe und Menü-Knopf stehen. Eine 2-px-Linie in Sky→Baby zeigt den Lesefortschritt im Artikel. Kein Layout-Sprung: Der Kopf wird im kompakten Zustand `fixed`, die ursprüngliche Höhe wird als Platzhalter reserviert.

**Barrierefreiheit:** Fokus-Reihenfolge unverändert; Lupen-Knopf mit `aria-label="Suche"`, sichtbarer Fokus über bestehendes `:focus-visible`; Kontrast Ink auf Weiß 15:1; bei `prefers-reduced-motion` keine Übergänge, Fortschrittslinie aus. Leistung: ein passiver Scroll-Listener mit requestAnimationFrame, keine Bibliothek.

### 1. Markup (Header-Template-Part, im wp:html-Block der Werkzeugleiste, vor dem `<form>` ergänzen)
```html
<a class="ma-compact-search" href="https://medizin-aktuell.eu/?s=" aria-label="Suche"></a>
```
(EN-Seiten: im bestehenden `ma-head-js` zusätzlich `href='/en/?s='` und `aria-label='Search'` setzen.)

### 2. JavaScript (neuer `<script id="ma-compact-js">` direkt nach `ma-head-js`)
```js
(function(){
 var R=document.documentElement,H=document.querySelector('header.wp-block-template-part');if(!H)return;
 var full=0,on=false,tick=false,A=document.querySelector('.ma-article');
 function measure(){if(!on){full=H.offsetHeight;R.style.setProperty('--ma-head-h',full+'px');}}
 function upd(){
  var y=window.scrollY;
  if(!on&&y>140){on=true;R.classList.add('ma-compact');}
  else if(on&&y<80){on=false;R.classList.remove('ma-compact');}
  if(A){var r=A.getBoundingClientRect(),d=r.height-innerHeight;H.style.setProperty('--ma-prog',d>0?Math.min(1,Math.max(0,-r.top/d)):0);}
  tick=false;
 }
 measure();addEventListener('resize',measure,{passive:true});
 addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});upd();
})();
```

### 3. CSS (am Ende von „ma-design“ oder als Abschnitt im Zusatz-CSS)
```css
/* ===== Kompakter Kopf beim Scrollen (Vorschlag 02.11.2026) ===== */
html{scroll-padding-top:84px;}
.ma-lex-item{scroll-margin-top:84px!important;}
.ma-compact .wp-site-blocks{padding-top:var(--ma-head-h,0)!important;}
.ma-compact header.wp-block-template-part{position:fixed!important;top:0;left:0;right:0;display:flex;align-items:center;gap:18px;height:62px;padding:0 clamp(16px,2.5vw,32px);background:rgba(255,255,255,.86);box-shadow:0 1px 0 var(--ma-hair),0 12px 30px -26px rgba(11,34,54,.55);}
.admin-bar.ma-compact header.wp-block-template-part,.ma-compact .admin-bar header.wp-block-template-part{top:32px;}
.ma-compact .ma-masthead{display:flex!important;align-items:center;gap:18px;flex:1;min-width:0;padding:0!important;}
.ma-compact .ma-masthead-row{display:block!important;padding:0!important;margin:0!important;max-width:none;}
.ma-compact .ma-tagline,.ma-compact .ma-pulse{display:none!important;}
.ma-compact .ma-wordmark{font-size:1rem!important;letter-spacing:.18em!important;}
.ma-compact .ma-hauptnavigation{flex:1;margin:0!important;padding:0!important;}
.ma-compact .ma-tools{flex:0 0 auto;padding:0!important;border:0!important;background:none!important;gap:8px!important;}
.ma-compact .ma-tools form,.ma-compact .ma-tool-quiz{display:none!important;}
.ma-compact .ma-tools .ma-tool{height:38px!important;padding:0 12px!important;font-size:.8rem;}
.ma-compact-search{display:none;width:38px;height:38px;border-radius:10px;background:#fff;box-shadow:inset 0 0 0 1px #C6DBEB;position:relative;}
.ma-compact-search::before{content:"";position:absolute;inset:0;margin:auto;width:16px;height:16px;background:#0F4C7E;-webkit-mask:var(--ma-ic-search) center/contain no-repeat;mask:var(--ma-ic-search) center/contain no-repeat;}
.ma-compact-search:hover{box-shadow:inset 0 0 0 1px var(--ma-cobalt);background:var(--ma-mist);}
.ma-compact .ma-compact-search{display:inline-block;}
.ma-compact header.wp-block-template-part::after{content:"";position:absolute;left:0;bottom:-1px;height:2px;width:calc(var(--ma-prog,0) * 100%);background:linear-gradient(90deg,var(--ma-sky),var(--ma-baby));border-radius:0 2px 2px 0;}
@media (max-width:1100px){.ma-compact .ma-hauptnavigation{display:none!important;}}
@media (max-width:781px){
 .ma-compact header.wp-block-template-part{height:56px;gap:10px;}
 .ma-compact .ma-wordmark{font-size:.92rem!important;letter-spacing:.14em!important;}
 .ma-compact .ma-hauptnavigation{display:flex!important;flex:0 0 auto;order:3;}
 .ma-compact .ma-hauptnavigation .wp-block-navigation__container{display:none!important;}
 .ma-compact .ma-tools .ma-tool{display:none!important;}
}
@media (prefers-reduced-motion:reduce){.ma-compact header.wp-block-template-part::after{display:none;}}
```
Hinweise zur Umsetzung: Unter 1100 px verschwinden im kompakten Zustand die Rubriken (sonst Umbruch) – erreichbar über den WordPress-Menü-Knopf (overlayMenu „mobile“) bzw. nach oben scrollen. Nach Freigabe zuerst auf einer Vorschau prüfen (Artikel, Lexikon-Buchstabenseite mit #Anker, Startseite mit Slider, EN-Seite), dann `wp_verify_rendered_page` + Cache leeren.

---

## Entwurf 03.11.2026 – Fußbereich als Navigations- und Abo-Zentrale (Design) – UMGESETZT 03.11.2026

**Umsetzung (03.11.2026):** Footer-Template-Part 2388 komplett ersetzt (Markup + CSS wie unten, zusätzlich Klassen .ma-fcol-rub/.ma-fcol-wis/.ma-fcol-ueb, .ma-f-zuk, .ma-f-such für den EN-Tausch). Skript `ma-foot-js`: auf EN-Seiten (html lang en) Claim, Knöpfe („Subscribe to our Shorts on YouTube“, „Deutsche Ausgabe“ → /), Spaltentitel (Sections/Knowledge/About us), Rubriken → /en/category/…, Lexikon/Quiz → /en/medical-encyclopedia/, /en/medical-quiz/, Hinweis und Rechtslinks auf Englisch. „Über uns“-Links zeigen weiter auf die deutschen Seiten (keine EN-Fassungen vorhanden). Lokale Kopie: /home/claude/medizin-aktuell/footer/new_footer.html. Rückgängig: Undo-Token 533a9ac47c893401d95f79961a0ff0f4 (bis 06.11.2026) bzw. WordPress-Revision.

**Ist-Stand (gelesen 03.11.2026, Template-Part lancr//footer, Stilblock „ma-footer-style“):** Zentrierter Block: Wortmarke, Claim in Versalien mit 0,3em Sperrung (4 Zeilen, schwer lesbar), eine Zeile mit 7 Rubriken in 0,7rem-Versalien, darunter Hinweis (#7F93A8 auf #0A2A45 = Kontrast 4,6:1, knapp) und 5 Rechtslinks. Es fehlen: Lexikon/Quiz als Werkzeuge, YouTube-Abo, Link zur englischen Ausgabe, Copyright. Der Link „Lexikon“ zeigt auf /category/lexikon/ statt auf das Lexikon-Portal /medizin-lexikon/. Rubriken im Fuß weichen von den 7 Menü-Rubriken ab.

**Idee:** Vierspaltiges, ruhiges Raster. Spalte 1: Wortmarke mit dem bekannten Kreuz-Signet (wie im Kopf), Claim in normaler Schreibweise, zwei Knöpfe „Shorts auf YouTube abonnieren“ (weiß, Kanal-Link, kein eingebettetes Skript) und „English edition“ (/en/). Spalten 2–4: „Rubriken“ (identisch mit Hauptmenü), „Wissen“ (Medizin-Lexikon, Medizin-Quiz mit den vorhandenen Icons, Reihe Zukunft der Medizin, Suche), „Über uns“ (Herausgeber, Redaktion & Qualität, Werben). Basiszeile: Hinweis + Impressum, Datenschutz, © 2026. Handy: Marke volle Breite, darunter 2 Spalten, Tippflächen ≥ 32 px.

**Nutzen:** wirkt wie ein seriöses Fachportal statt Visitenkarte; jede Seite endet mit internen Links zu Lexikon/Quiz (SEO, Verweildauer) und einem Abo-Aufruf (Hebel YouTube 5).

**Barrierefreiheit:** Texte 0,84–0,95rem statt 0,7rem Versalien; Hinweis #9DB4C8 (6,9:1), Links #E6EEF6 (12,5:1), Spaltentitel #8FD6FF (9,3:1); jede Spalte `<nav aria-label>` mit Überschrift; Fokus über bestehendes `:focus-visible`. EN-Seiten: Beschriftungen im vorhandenen Muster von `ma-head-js` per kleinem Skript tauschen (Rubriken → /en/category/…, „Subscribe to our Shorts on YouTube“, „Deutsche Ausgabe“ → /).

(Vollständiger Code: siehe live Post 2388 bzw. lokale Kopie /home/claude/medizin-aktuell/footer/new_footer.html.)

---

## Entwurf 03.11.2026 (Abend) – Indexierung beschleunigen: Search Console + IndexNow (Wachstum)

**Ausgangslage (03.11.2026):** 95 Besucher/30 Tage (1 % des Ziels, 19 % des Meilensteins 500 bis Ende Nov.). Top-Seiten der letzten 7 Tage sind fast nur Startseite, Suche und Datenschutz – organische Einstiege über Lexikon- und Artikelseiten fehlen noch. Gleichzeitig wachsen täglich Hunderte Lexikon-Einträge, 5–10 ausführliche Lexikonseiten, 15+15 Begriffsseiten und DE/EN-Artikel. Engpass ist nicht mehr der Inhalt, sondern dass Suchmaschinen ihn kennen. Auf der Website sind **Site Kit by Google** und **Rank Math SEO** bereits aktiv (03.11.2026 geprüft) – beides kostenlos, nichts zu kaufen.

**Vorschlag (3 Schritte, ca. 15 Minuten für Dr. Atalay):**
1. **Google Search Console über Site Kit verbinden** (WP-Admin → Site Kit → Einstellungen → „Search Console“ verbinden, Google-Login). Danach in der Search Console die Rank-Math-Sitemap `https://medizin-aktuell.eu/sitemap_index.xml` einreichen und unter „Seiten“ prüfen, wie viele URLs indexiert sind.
2. **IndexNow in Rank Math einschalten** (Rank Math → Dashboard → Modul „Instant Indexing“ aktivieren → Reiter IndexNow, Beitragstypen Beiträge + Seiten). Jede neue oder geänderte Seite wird damit automatisch an Bing, Ecosia, DuckDuckGo-Partner, Yandex u. a. gemeldet – meist innerhalb von Stunden statt Wochen. Kein Konto nötig.
3. **Bing Webmaster Tools** (kostenlos): mit Microsoft-Konto anmelden → „Aus Google Search Console importieren“ (1 Klick, übernimmt Bestätigung und Sitemap).

**Was Claude danach übernehmen kann (nach Freigabe):** Search-Console-Daten in den 6-Stunden-Bericht aufnehmen (Impressionen, Klicks, indexierte Seiten, Top-Suchbegriffe), wöchentlich Seiten mit vielen Impressionen und wenig Klicks melden und dafür bessere SEO-Titel/Beschreibungen vorschlagen (Rank Math), nicht indexierte Lexikonseiten auflisten.

**Erwarteter Effekt (Schätzung, keine Garantie):** Bei mehreren Tausend indexierbaren Lexikon-/Artikel-URLs ist die Indexierung der größte Einzelhebel für den Meilenstein 500 Besucher/Monat. Erste organische Klicks typischerweise nach 2–4 Wochen; Bing/Ecosia über IndexNow oft schneller. Zusätzlich liefert die Search Console erstmals echte Suchbegriffe – Grundlage für Themenwahl der Lexikon-Tiefe und der Shorts.

**Aufwand:** Dr. Atalay ca. 15 Min. (Google- und Microsoft-Login, 2 Klicks in Rank Math). Claude: keiner bis zur Freigabe; danach Berichts-Erweiterung ca. 1 Lauf.

**Risiken/Regeln:** Keine Kosten, keine Werbung, keine Datenweitergabe an Dritte über das bereits genutzte Google Analytics hinaus (Search Console nutzt keine Besucher-Cookies, keine Banner-Änderung nötig). Datenschutzerklärung: Search Console/IndexNow verarbeiten keine personenbezogenen Besucherdaten – kein Anpassungsbedarf erwartet, bei Bedarf prüfen.

**Hinweis Messung:** Die Supermetrics-Testphase endet laut Connector in 2 Tagen (ca. 05.11.2026). Ohne Abo fehlen dem Bericht danach die GA4-Zahlen. Kostenlose Alternative ohne Kauf: Search Console/Site Kit (nach Schritt 1) bzw. die Statistik-Tools des WordPress-Connectors als Ersatzquelle für den Bericht.

---

## Entwurf 05.11.2026 – Shorts zusätzlich als Instagram Reels und Facebook Reels (Wachstum)

**Ausgangslage (05.11.2026, 13:13):** Website 114 Besucher/30 Tage (1,1 % von 10.000; 23 % des Meilensteins 500). YouTube 2 Abonnenten (0,2 % von 1.000; 4 % des Meilensteins 50), Aufrufe nur im niedrigen dreistelligen Bereich pro Woche. In Metricool sind bis 12.11. acht fertige Shorts eingeplant (je 18:00, 1/Tag, keine Dubletten) – **alle nur für YouTube**. Jedes Video, das ohnehin produziert wird, erreicht damit nur einen Kanal. In ZIELE-WACHSTUM.md als Hebel YouTube 4 und in YOUTUBE-SERIEN-REGELN.md („Weitere Kanäle“) notiert, aber noch nicht umgesetzt – einziger Engpass ist die Kontoverbindung, die nur Dr. Atalay selbst machen kann.

**Vorschlag:** Dieselben Shorts zusätzlich als **Instagram Reel** und **Facebook Reel** veröffentlichen (TikTok optional als 3. Schritt). Metricool ist vorhanden und unterstützt diese Netzwerke im bestehenden Plan; die eingeplanten Beiträge haben bereits einen Instagram-Datenblock, es fehlt nur das verbundene Konto.

**Was Dr. Atalay tun müsste (ca. 10–15 Min., kostenlos):**
1. Falls noch nicht vorhanden: Instagram-Konto „medizin.aktuell“ (oder ähnlich) als **Business-/Creator-Konto** anlegen und mit einer Facebook-Seite „Medizin Aktuell“ verknüpfen (Instagram-App → Einstellungen → Kontotyp; Facebook → Seite erstellen). Bio-Text (Vorschlag): „Medizin verständlich erklärt · Studien eingeordnet · Lexikon & Quiz · Allgemeine Information, keine ärztliche Beratung“ + Link https://medizin-aktuell.eu.
2. In **Metricool → Einstellungen → Verbindungen** Instagram und Facebook verbinden (Meta-Login, Seite auswählen). Optional TikTok.
3. Im Chat „Vorschlag freigeben“ schreiben.

**Was Claude danach übernimmt:**
- Die 8 eingeplanten Shorts (Metricool-IDs 412915129, 412915314, 412915739, 412915436, 412915904, 412915602, 412916043, 412916269) per updateScheduledPost um die Netzwerke Instagram (Reel) und Facebook (Reel) ergänzen – gleiche Uhrzeit, keine Doppel-Einplanung.
- **Eigener, kürzerer Begleittext je Netzwerk** (YouTube-Texte sind ca. 3.000 Zeichen, Instagram erlaubt max. 2.200, Links sind dort nicht klickbar): Hook-Satz, 2–3 Kernaussagen, „Ganzer Beitrag mit Quellen: Link in der Bio“, Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung. Stimme KI-generiert.“, 5–8 Hashtags (#medizin #gesundheit + Serien-Hashtag). Facebook mit klickbarem Link zum DE-Beitrag.
- KI-Kennzeichnung: Hinweis im Text; bei Meta zusätzlich „KI-Info“-Kennzeichnung, sofern Metricool die Option anbietet.
- Bericht erweitert: Reel-Aufrufe und Follower je Netzwerk (Metricool-Analytics).
- Künftige Shorts (ab Woche 3) automatisch auf allen verbundenen Kanälen einplanen.

**Erwarteter Effekt (Schätzung, keine Garantie):** Gleicher Produktionsaufwand, 2–3 zusätzliche Ausspielwege für jedes Video. Kurzvideos neuer Konten werden auch Nicht-Followern gezeigt; medizinische Erklärformate mit Hook funktionieren auf Reels erfahrungsgemäß gut. Erwartet werden mehr Aufrufe pro Short, mehr Besuche über „Link in der Bio“/Facebook-Link und indirekt mehr YouTube-Abos (Kanal-Hinweis im Abspann). Der Effekt ist nach 2–3 Wochen im Bericht messbar.

**Aufwand:** Dr. Atalay 10–15 Min. (einmalig). Claude ca. 1 Lauf für die Umstellung der 8 Einplanungen, danach automatisch.

**Regeln/Risiken:** Keine Kosten, keine Werbung (keine bezahlte Bewerbung von Beiträgen), HWG wie bei YouTube (keine Heilversprechen, nur Wirkstoffnamen), kein „Medizinisch geprüft von“. Kommentare auf Instagram/Facebook brauchen gelegentlich einen Blick (Moderation durch Dr. Atalay oder Hinweis im Bericht). Datenschutzerklärung: Social-Media-Auftritte (Instagram/Facebook) dort ergänzen, weil Meta für Seiten-Insights gemeinsam verantwortlich ist (Art. 26 DSGVO) – Textvorschlag liefert Claude nach Freigabe.

---

## Entwurf 05.11.2026 (Mittag) – Artikel-Typografie & Inhaltsverzeichnis (Design)

**Ist-Stand (gelesen 05.11.2026, Stilblock „ma-design“ im Header 2386, Zusatz-CSS 2465, Template lancr//single):** Artikelspalte 66 % (≈ 650 px Textbreite), Fließtext 1,0625rem/1,72 in Lato, keine Silbentrennung (lange deutsche Fachwörter reißen auf dem Handy große Lücken), Absätze ohne eigenen Abstand-Rhythmus, h2 nur durch Größe abgesetzt (lange Beiträge wirken wie eine Textwand), kein Inhaltsverzeichnis, keine Sprungmarken. Viele Beiträge sind durch die Vertiefung jetzt 650–900+ Wörter lang.

**Idee:**
1. **Lesbarkeit:** Fließtext fluid 17→18 px, Zeilenhöhe 1,75, Zeilenlänge max. 68 Zeichen, Absatzabstand 1,15em, `hyphens:auto` (Seite hat lang="de"/"en"), Lead-Absatz etwas größer, Ziffern einheitlich.
2. **Gliederung:** h2 mit kurzer Sky→Baby-Akzentlinie darüber (gleiche Formensprache wie Fuß und Quellenliste), `text-wrap:balance`, `scroll-margin-top` für Sprünge.
3. **Automatisches Inhaltsverzeichnis „Inhalt“** (ab 3 h2) direkt nach dem Lead: nummeriert 01, 02 … wie die Quellenliste, mit Lesezeit; Desktop geöffnet und zweispaltig, Handy eingeklappt (`<details>`, eine Zeile). Auf EN-Seiten „Contents“ / „min read“. Kein Plugin, kein Eingriff in Beitragsinhalte – nur Skript + CSS im Header-Template.

**Nutzen:** ruhigeres, „fachjournalistisches“ Schriftbild; schnellere Orientierung in langen Beiträgen (Verweildauer); Sprungmarken können von Google als „Springe zu“-Links im Suchergebnis gezeigt werden (Klickrate) und verbessern die Teilbarkeit einzelner Abschnitte.

**Barrierefreiheit:** `<details>/<summary>` ist nativ per Tastatur bedienbar; `<nav aria-label="Inhalt">` um die Liste; Kontraste: Ink auf #F3F8FC 15:1, Slate-Überschrift 5,9:1; Fokus über bestehendes `:focus-visible`; bei `prefers-reduced-motion` keine Pfeil-Animation.

### 1. CSS (am Ende von „ma-design“)
```css
/* ===== Artikel-Typografie & Inhaltsverzeichnis (Vorschlag 05.11.2026) ===== */
.wp-block-post-content{font-size:clamp(1.0625rem,.98rem + .3vw,1.125rem);line-height:1.75;-webkit-hyphens:auto;hyphens:auto;font-variant-numeric:lining-nums;}
.wp-block-post-content > p,.wp-block-post-content > ul,.wp-block-post-content > ol{max-width:68ch;}
.wp-block-post-content > p{margin:0 0 1.15em;}
.wp-block-post-content > p:first-child{font-size:1.22rem;line-height:1.58;-webkit-hyphens:manual;hyphens:manual;}
.wp-block-post-content h2{position:relative;margin:2.6em 0 .7em!important;padding-top:.85em;scroll-margin-top:96px;text-wrap:balance;}
.wp-block-post-content h2::before{content:"";position:absolute;top:0;left:0;width:36px;height:3px;border-radius:2px;background:linear-gradient(90deg,var(--ma-sky),var(--ma-baby));}
.wp-block-post-content h3{scroll-margin-top:96px;color:var(--ma-night);}
.ma-toc{margin:0 0 2.2rem;padding:14px 20px;border-radius:var(--ma-r-sm);background:var(--ma-bg);box-shadow:var(--ma-ring);}
.ma-toc summary{display:flex;align-items:center;justify-content:space-between;gap:12px;cursor:pointer;list-style:none;font-family:var(--ma-display);font-weight:600;font-size:.76rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ma-slate);}
.ma-toc summary::-webkit-details-marker{display:none;}
.ma-toc summary span{letter-spacing:0;text-transform:none;font-weight:400;color:var(--ma-silver);font-family:var(--ma-sans);font-size:.8rem;}
.ma-toc summary::after{content:"";width:8px;height:8px;border-right:2px solid var(--ma-cobalt);border-bottom:2px solid var(--ma-cobalt);transform:rotate(45deg) translateY(-3px);transition:transform .2s;}
.ma-toc[open] summary::after{transform:rotate(-135deg);}
.ma-toc ol{margin:.75rem 0 2px!important;padding:0!important;list-style:none!important;counter-reset:t;columns:2;column-gap:28px;}
.ma-toc li{counter-increment:t;break-inside:avoid;position:relative;padding:.3em 0 .3em 2.1em!important;margin:0!important;font-size:.93rem;line-height:1.4;}
.ma-toc li::before{content:counter(t,decimal-leading-zero);position:absolute;left:0;top:.55em;font-family:var(--ma-display);font-size:.7rem;color:var(--ma-sky);}
.ma-toc a{color:var(--ma-ink)!important;background:none!important;}
.ma-toc a:hover{color:var(--ma-cobalt)!important;}
@media (max-width:781px){.ma-article{padding:22px 18px!important;}.wp-block-post-content{font-size:1.0625rem;line-height:1.7;}.ma-toc ol{columns:1;}}
@media (prefers-reduced-motion:reduce){.ma-toc summary::after{transition:none;}}
```
Achtung: Die bestehende Regel `h3:last-of-type` (Quellen) bleibt unberührt; das Inhaltsverzeichnis nutzt `ol`, nicht `ul`, damit `h3:last-of-type + ul` nicht greift.

### 2. JavaScript (neuer `<script id="ma-toc-js">` im Header-Template nach `ma-head-js`)
```js
(function(){
 var c=document.querySelector('.single .wp-block-post-content');if(!c)return;
 var hs=[].slice.call(c.querySelectorAll(':scope > h2')).filter(function(h){return !h.closest('.ma-faq,.ma-kasten,.ma-warn')});
 if(hs.length<3)return;
 var en=document.documentElement.lang.indexOf('en')===0,used={};
 function slug(t){var s=t.toLowerCase().replace(/ä/g,'a').replace(/ö/g,'o').replace(/ü/g,'u').replace(/ß/g,'ss').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,60)||'abschnitt';var b=s,i=2;while(used[s]||document.getElementById(s))s=b+'-'+(i++);used[s]=1;return s;}
 var words=(c.textContent||'').trim().split(/\s+/).length,min=Math.max(1,Math.round(words/200));
 var d=document.createElement('details');d.className='ma-toc';if(matchMedia('(min-width:782px)').matches)d.open=true;
 var s=document.createElement('summary');s.textContent=en?'Contents ':'Inhalt ';
 var sp=document.createElement('span');sp.textContent=hs.length+(en?' sections · approx. '+min+' min read':' Abschnitte · ca. '+min+' Min. Lesezeit');s.appendChild(sp);d.appendChild(s);
 var nav=document.createElement('nav');nav.setAttribute('aria-label',en?'Contents':'Inhalt');var ol=document.createElement('ol');
 hs.forEach(function(h){if(!h.id)h.id=slug(h.textContent);var li=document.createElement('li'),a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;li.appendChild(a);ol.appendChild(li);});
 nav.appendChild(ol);d.appendChild(nav);
 var first=c.querySelector(':scope > p');(first?first:c.firstChild).insertAdjacentElement(first?'afterend':'beforebegin',d);
})();
```
**Umsetzung nach Freigabe:** CSS + Skript im Header-Template 2386 ergänzen, Undo-Token notieren, `wp_verify_rendered_page` auf 1 langen DE-Beitrag (z. B. /denervierung-nach-wilhelm/), 1 EN-Beitrag, 1 kurzen Beitrag (< 3 h2 → kein Verzeichnis), Lexikon-Begriffsseite (darf nicht betroffen sein: Selektor nur `.single`), dann Cache leeren. Vergleichsbild: Chat 05.11.2026 (Datei vergleich_typografie_2026-11-05.png).

---

## Entwurf 05.11.2026 (Abend) – Suchergebnisseite als „Wissens-Suche“ (Design)

**Warum jetzt:** Die Suche ist laut GA4 (letzte 7 Tage) die **zweithäufigste Seite** (/?s= 8 von 61 Besuchern, nach der Startseite). Wer sucht, hat ein konkretes Anliegen – hier entscheidet sich, ob er bleibt.

**Ist-Stand (gelesen 05.11.2026, Template lancr//search, Stile in „ma-design“ Header 2386 + Zusatz-CSS 2465; Stichprobe /?s=diabetes und wp_search):**
- Kopf nur „Suchergebnisse für: „diabetes““ – **kein Suchfeld** auf der Ergebnisseite (Suchfeld nur im Block „keine Treffer“); Begriff ändern geht nur über die kleine Werkzeugleiste.
- Treffer gemischt **Deutsch und Englisch** (z. B. „Gastroscopy“ neben „Gastroskopie“, „Albumin“ doppelt) – wirkt wie Dubletten.
- Treffer sind überwiegend **Lexikon-Seiten ohne Titelbild**; das 2-Spalten-Kartenraster (für Beiträge mit 16:9-Bild gebaut) zeigt sie als leere, ungleich hohe Kacheln ohne Rubrik. Keine Kennzeichnung Lexikon / Beitrag / Rechner, keine Trefferzahl, Suchbegriff nicht hervorgehoben.
- Seitenleiste „Fachbereiche/Themen“ ohne Bezug zur Suche. Seite ist korrekt `noindex, follow`.

**Vorschlag:**
1. **Großes Suchfeld im Kopf** (56 px, vorbefüllt, Kicker „Suche in Medizin Aktuell“, Knopf „Suchen“), darunter **Trefferzahl**.
2. **Filter-Chips** „Alle · Lexikon · Beiträge · Rechner“ mit Anzahl (Tastatur-bedienbar, `aria-pressed`).
3. **Trefferliste statt Kartenraster:** einzeilige Ergebniszeilen mit **Typ-Plakette** (Beitrag = Night, Lexikon = Baby-soft, Rechner = Grün), Pfad („Medizin-Lexikon › A“ bzw. Rubrik · Datum), Titel, Auszug mit **hervorgehobenem Suchbegriff** (`<mark>`, Unterstrich-Stil in Baby-Blau); kleines 4:3-Bild nur bei Beiträgen mit Titelbild. Rechner-/exakte Titeltreffer leicht hervorgehoben oben.
4. **Sprache trennen:** Auf DE nur deutsche, auf /en/ nur englische Treffer (Meta `ma_lang` bzw. URL-Präfix /en/); Hinweis „Ergebnisse auf Englisch ausgeblendet (einblenden)“.
5. **Seitenleiste „Häufig gesucht“** (Night-Kasten): Lexikon-Grundbegriffe, Quiz, Reihe – statt Schlagwortwolke; Fachbereiche bleiben darunter.
6. Handy: Chips waagerecht wischbar, Auszug 3 Zeilen, Seitenleiste entfällt.

**Technik (nach Freigabe):**
- Template lancr//search: Kopf-Gruppe um `wp:search` (Klasse `ma-search-hero`, Label sichtbar für Screenreader) ergänzen; Query-Block Klasse `ma-grid` → `ma-results`; Seitenleiste-Box „Häufig gesucht“ (statische Links).
- CSS-Abschnitt „ma-search-results“ in „ma-design“ (Listenzeile, Plaketten, Chips, mark).
- Kleines Skript `ma-search-js` (Header): Typ aus URL ableiten (/medizin-lexikon/, /en/medical-encyclopedia/ → Lexikon; /gesundheitsrechner/ → Rechner; sonst Beitrag), Plakette + Pfad setzen, Suchbegriff im Auszug markieren (Textknoten, kein innerHTML), Chips filtern clientseitig auf der aktuellen Seite.
- Sprachtrennung + korrekte Trefferzahl serverseitig: kleines PHP-Snippet (WPCode, `pre_get_posts` nur bei `is_search()` im Frontend: Meta `ma_lang` = Sprache der Seite; `posts_per_page` 20). Alternative ohne PHP: nur clientseitig ausblenden (dann stimmt die Zahl je Seite nicht exakt).
- Prüfung: /?s=diabetes, /?s=botox, /en/?s=diabetes, Suche ohne Treffer, Seite 2; `wp_verify_rendered_page` + Cache leeren; Undo-Token notieren.

**Barrierefreiheit:** sichtbares Label/`aria-label` am Suchfeld, Fokusring über `:focus-visible` (+ Baby-soft-Halo), Kontraste: Plakette Night/Weiß 15:1, #0F4C7E auf #E2F3FD 7,9:1, Grün #0E5A3A auf #E8F6EF 7,4:1, Pfadzeile Silver nur ergänzend (Titel trägt die Info); `<mark>` zusätzlich farbunabhängig durch Unterstrich-Fläche; Trefferzahl als `role="status"`.

**Nutzen:** Suchende finden schneller den passenden Lexikon-Eintrag oder Beitrag (weniger Abbrüche, mehr Seiten je Besuch), keine scheinbaren Dubletten DE/EN, und die Seite wirkt wie ein Fachportal statt wie ein Blog-Archiv. Vergleichsbild: Chat 05.11.2026 (vergleich_suche_2026-11-05.png).


---

## Entwurf 06.11.2026 – Rubrik- und Themenköpfe (Design)

**Warum jetzt:** Rubrik- und Schlagwortseiten sind Einstiegsseiten aus Menü, Fuß, Karten-Plaketten und Suchmaschinen. In den letzten 7 Tagen lag **/tag/crispr-cas9/ auf Platz 4** der meistbesuchten Seiten (7 Sitzungen, MonsterInsights), dazu mehrere Rubrikseiten (Forschung, Aktuelle Nachrichten, Genetik). Gleichzeitig wächst jede Rubrik täglich (z. B. Aktuelle Nachrichten 55, Forschung 39, Pharma 22, Genetik 21, Dermatologie 18 Beiträge).

**Ist-Stand (gelesen 06.11.2026, Template lancr//archive, Stil „ma-design“ im Header 2386):** Gruppe `.ma-archive-head` = Verlaufskarte mit Rasterlinien, darin nur `wp:query-title` (ohne Präfix) und `wp:term-description`. Es fehlt: Einordnung (Rubrik oder Thema?), Brotkrumen, Umfang/Aktualität, Unterrubriken (z. B. Dermatologie › Dermakosmetik 13, Plastische Chirurgie › Rekonstruktive 12 / Verbrennungschirurgie 2), Brücke zu Lexikon, Quiz und Shorts. Auf dem Handy nimmt die Karte Platz weg, ohne Orientierung zu geben. Kategorie-Beschreibungen sind überwiegend nicht gepflegt (Stichprobe nötig vor Umsetzung).

**Vorschlag:**
1. **Brotkrumen** „Startseite › Rubriken › Dermatologie“ (bzw. „› Themen ›“ bei Schlagwörtern; EN: Home › Sections / Topics), klein über dem Titel – zusätzlich als BreadcrumbList über Rank Math (dort nur einschalten, kein neues Schema).
2. **Kicker** mit Icon-Kachel im Stil der Lexikon-Kachel (Verlauf #5FB4E8 → Cobalt → #0F4C7E), Text „RUBRIK“ bzw. „THEMA“; je Rubrik ein schlichtes Linien-Symbol (Fallback: allgemeines Kreuz-Signet).
3. **Titel + Beschreibung** (max. 58 Zeichen Zeilenlänge). Für alle aktiven DE- und EN-Rubriken liefert Claude nach Freigabe je 1–2 Sätze (eigene Formulierung, HWG-konform) per wp_update_term – nützt auch Google (Archivseiten-Beschreibung).
4. **Metazeile:** „18 Beiträge · zuletzt aktualisiert 05.11.2026 · auch auf Englisch“ (EN-Link zur Partner-Rubrik).
5. **Chips:** „Alle“ + Unterrubriken mit Anzahl + 2–3 verwandte Rubriken (feste Zuordnungstabelle im Skript, z. B. Dermatologie → Ästhetische Medizin, Laser-Medizin, Wundmanagement); auf dem Handy waagerecht wischbar.
6. **Kasten „Wissen zum Thema“** (Night-Fläche, rechts): Lexikon (Bereich passend zur Rubrik), Quiz, Shorts-Kanal. Handy: zwei 44-px-Knöpfe „Lexikon“ und „Quiz“ unter den Chips.

**Technik (nach Freigabe, ohne PHP):**
- Template lancr//archive: in `.ma-archive-head` den Klassennamen `kh` ergänzen und einen `wp:html`-Block mit leeren Hüllen `<nav class="kh-crumb">`, `<div class="kh-kick">`, `<p class="kh-meta">`, `<ul class="kh-chips">`, `<aside class="kh-side">` einfügen; `wp:query-title` und `wp:term-description` bleiben (Überschrift h1 bleibt serverseitig gerendert).
- Skript `ma-archive-js` (Header 2386): liest Slug aus der URL (/category/…, /tag/…, /en/category/…), holt per REST `/wp-json/wp/v2/categories?slug=…&_fields=id,count,parent,link` bzw. `tags`, Unterrubriken `?parent=ID`, letzte Änderung `/wp/v2/posts?categories=ID&per_page=1&_fields=modified`; befüllt Hüllen per `textContent` (kein innerHTML). Zuordnung Rubrik → Symbol, verwandte Rubriken, Lexikon-Bereichscode und EN-Partner als kleine JSON-Tabelle im Skript. Ohne JavaScript bleibt der heutige Kopf (Titel + Beschreibung) – kein Ausfall.
- CSS-Abschnitt „ma-archive-head“ (Auszug, vollständige Nachbildung lokal: scratchpad/kh/mock.html):
```css
/* ===== Rubrik-/Themenkopf (Vorschlag 06.11.2026) ===== */
.ma-archive-head.kh{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:clamp(20px,3vw,40px);align-items:stretch;padding:clamp(24px,3.4vw,40px)!important;}
.kh>*{min-width:0}
.kh-crumb{font-size:.78rem;color:var(--ma-slate);margin:0 0 14px}.kh-crumb a{color:var(--ma-slate)}.kh-crumb span{margin:0 6px;color:var(--ma-silver)}
.kh-kick{display:flex;align-items:center;gap:12px;margin:0 0 10px}
.kh-ic{width:44px;height:44px;border-radius:12px;background:linear-gradient(135deg,#5FB4E8,var(--ma-cobalt) 60%,#0F4C7E);box-shadow:0 6px 16px -6px rgba(46,155,224,.6);display:grid;place-items:center}
.kh-lab{font-family:var(--ma-display);font-size:.7rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#0F4C7E}
.kh .wp-block-query-title{text-wrap:balance}
.kh .wp-block-term-description{font-size:1.04rem;line-height:1.6;color:#22394E;max-width:58ch}
.kh-meta{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:.84rem;color:var(--ma-slate);margin:0 0 18px}
.kh-meta i{font-style:normal;display:inline-flex;align-items:center;gap:6px}.kh-meta i::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--ma-sky)}
.kh-chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.kh-chips a{display:inline-block;padding:.42em .95em;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px #C6DBEB;font-family:var(--ma-display);font-size:.8rem;font-weight:500;color:var(--ma-ink)!important}
.kh-chips a[aria-current]{background:var(--ma-night);color:#fff!important;box-shadow:none}
.kh-side{background:var(--ma-night);color:#E6EEF6;border-radius:14px;padding:20px 20px 16px}
.kh-side h2{font-family:var(--ma-display);font-size:.7rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--ma-baby);margin:0 0 12px}
.kh-side li a{display:flex;align-items:center;gap:10px;padding:9px 0;border-top:1px solid rgba(143,214,255,.16);color:#fff!important}
.kh-side li a small{display:block;color:#9DB4C8;font-size:.76rem}
@media (max-width:781px){
 .ma-archive-head.kh{grid-template-columns:1fr;padding:20px 18px!important;gap:16px}
 .kh-chips{flex-wrap:nowrap;overflow-x:auto;margin:0 -18px;padding:0 18px 4px;scrollbar-width:none}.kh-chips a{white-space:nowrap}
 .kh-side{display:flex;padding:0;background:none}.kh-side h2,.kh-side small,.kh-side li:nth-child(3){display:none}
 .kh-side ul{display:flex;gap:8px;width:100%}.kh-side li{flex:1;min-width:0}
 .kh-side li a{justify-content:center;min-height:44px;border:0;border-radius:10px;background:var(--ma-night)}
}
```

**Barrierefreiheit:** Brotkrumen als `<nav aria-label="Brotkrumen">` (EN „Breadcrumb“), aktuelle Unterrubrik `aria-current="page"`, Kasten als `<aside aria-label="Wissen zum Thema">`, Icon-Kachel `aria-hidden`. Kontraste: Ink auf Weiß/Mist ≥ 14:1, Slate-Metazeile 5,9:1, #0F4C7E-Kicker auf Mist 8,1:1, Weiß auf Night 15:1, #9DB4C8 auf Night 6,9:1, Baby auf Night 9,3:1. Tippflächen ≥ 44 px auf dem Handy. Keine Animation (reduced-motion unkritisch).

**Nutzen:** Rubrik- und Themenseiten werden zu echten Einstiegsseiten: Besucher sehen sofort Umfang, Aktualität und Unterthemen, finden ohne Umweg zu Lexikon und Quiz (mehr Seiten je Besuch, weniger Absprünge – Absprungrate 7 Tage aktuell 72,8 %), und gepflegte Rubrikbeschreibungen verbessern die Darstellung in Suchmaschinen.

**Prüfung nach Umsetzung:** /category/dermatologie/, /category/aktuelles-von-der-welt-der-medizin/ (55, Seite 2), /tag/crispr-cas9/, /en/category/dermatology/, eine Rubrik ohne Unterrubrik und eine leere Rubrik (Zahnmedizin 0 – Kopf ohne Meta, Hinweis bleibt); `wp_verify_rendered_page` + Cache leeren; Undo-Token notieren. Vergleichsbild: Chat 06.11.2026 (vergleich_rubrikkopf_2026-11-06.png).


---

## Entwurf 06.11.2026 (Mittag) – YouTube-Kanal als Schaufenster: Serien-Playlists, Kanal-Links, Trailer, Kommentar-Frage (Wachstum)

**Ausgangslage (06.11.2026, 13:17):** YouTube 2 Abonnenten (0,2 % von 1.000; 4 % des Meilensteins 50), Aufrufe 31.10.–03.11. zusammen 237 (neuere Tage noch ohne Daten). Website 145 Besucher/30 Tage laut MonsterInsights (1,5 % von 10.000; 29 % des Meilensteins 500). Ab 07.11. laufen täglich 2 Shorts (18:00 + 12:30 Reihe „Geschichte des Lasers“), dazu Mythos-Check und Wochenrückblick mit Videos – es entstehen also echte **Serien**. Auf dem Kanal sind sie aber nicht als Serien sichtbar: Wer einen Short gut findet und auf den Kanal tippt, sieht eine ungeordnete Liste. Hebel YouTube 3 (Serien/Playlists) aus ZIELE-WACHSTUM.md ist noch nicht umgesetzt.

**Wichtig zur Einordnung:** Links in Shorts-Beschreibungen und -Kommentaren sind bei YouTube seit 2023 nicht anklickbar. Der Weg zur Website führt daher über die **Links im Kanalprofil** – und der Weg zum Abo über einen Kanal, der auf den ersten Blick zeigt, was regelmäßig kommt.

**Vorschlag (4 Bausteine):**
1. **6 Serien-Playlists** (öffentlich, Reihenfolge = Teil 1, 2, 3 …):
   - „Geschichte des Lasers“ (5 Teile + „KI am Laser“, „Fleck weglasern?“)
   - „Die Zukunft der Medizin“ (2031 · 2036 · 2041)
   - „KI in der Medizin“ (Pathologie, Netzhaut, Hautkrebs, Mammographie …)
   - „Mythos-Check“ (neue Folgen Mo/Mi/Fr)
   - „Studien kurz erklärt“ (Süßstoffe, Kortison in Cremes, rotes Fleisch, Semaglutid …)
   - „Ästhetische Medizin – sicher informiert“ (Filler-Notfall, Laser, Botulinumtoxin …)
   Je Playlist ein Satz Beschreibung DE + EN (liefert Claude), Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung“.
2. **Kanalprofil:** Kurzbeschreibung („Medizin verständlich · Studien eingeordnet · täglich neu“ + Hinweis KI-Stimme) und 4 Profil-Links: medizin-aktuell.eu, Medizin-Lexikon, Medizin-Quiz, English edition – jeweils mit `?utm_source=youtube&utm_medium=profil`, damit Besuche aus YouTube in Analytics sichtbar werden.
3. **Kanal-Startseite:** Bereiche (Regale) für die 3 stärksten Playlists; als Begrüßung für Nicht-Abonnenten einen vorhandenen, gut gemachten Short (z. B. „Medizin 2041“) oder später einen 30-Sek.-Kanaltrailer (Skript liefert Claude).
4. **Erster Kommentar je Short** (über Metricool, Feld „firstCommentText“ – vorab an 1 Beitrag testen, ob Metricool ihn bei YouTube setzt): „Teil 2 von 5 – die ganze Reihe ‚Geschichte des Lasers‘ als Playlist auf unserem Kanal. Welche Frage sollen wir als Nächstes klären?“ – Serienhinweis + Frage fördern Kommentare und Kanalbesuche. Anheften in der YouTube-Studio-App (1 Tipp je Video, optional).

**Was Dr. Atalay selbst tun müsste (ca. 20–30 Min., einmalig, kostenlos):** In YouTube Studio (Login nötig – Claude hat keinen YouTube-Zugang, Metricool kann keine Playlists anlegen): Playlists anlegen und Shorts zuordnen (Claude liefert fertige Liste Titel → Playlist), unter „Anpassung → Profil“ Beschreibung + Links eintragen, unter „Anpassung → Layout“ Regale + Begrüßungsvideo wählen. Danach „Vorschlag freigeben“ schreiben.

**Was Claude nach Freigabe übernimmt:** Zuordnungsliste aller veröffentlichten und eingeplanten Shorts zu den 6 Playlists, Playlist-Texte DE/EN, Profiltext, Trailer-Skript; erste Kommentare für die eingeplanten Shorts per Metricool (updateScheduledPost, nur Feld firstCommentText, nach Test an 1 Beitrag); künftige Shorts bekommen „Teil x von y“ im Titel bzw. Kommentar; im Bericht: Besuche mit utm_source=youtube.

**Erwarteter Effekt (Schätzung, keine Garantie):** Kein zusätzlicher Produktionsaufwand. Serien-Playlists erhöhen Folge-Aufrufe je Kanalbesucher; ein erkennbarer, regelmäßiger Kanal ist der häufigste Grund für ein Abo. Profil-Links machen YouTube erstmals zu einer messbaren Besucherquelle für die Website. Wirkung im Bericht nach 2–3 Wochen sichtbar (Abo-Gewinn je 1.000 Aufrufe, UTM-Besuche).

**Regeln:** Keine Kosten, keine Werbung, HWG unverändert (keine Heilversprechen in Playlist-Texten), KI-Stimme weiter gekennzeichnet, keine fremden Inhalte. Vergleichsbild: Chat 06.11.2026 (vergleich_youtube_kanal_2026-11-06.png, schematisch).


---

## Entwurf 06.11.2026 (Abend) – Quiz-Auswertung als teilbare Ergebnis-Karte (Design)

**Warum jetzt:** /medizin-quiz/ ist unter den Top-5-Seiten der letzten 7 Tage (5 Sitzungen, MonsterInsights), der Pool wächst täglich um 20 Fragen. Hebel Website 4 in ZIELE-WACHSTUM.md („teilbares Quiz-Ergebnis“) ist noch offen. Das Ende einer Runde ist der Moment mit der höchsten Motivation – heute endet er in einer nüchternen Tabelle.

**Ist-Stand (gelesen 06.11.2026, Projekt-Datei medizin-quiz/quiz_v2_gen.py; Quiz-JS `ma-quiz-js` im Header 2386, CSS `ma-quiz-css` auf den Seiten 5743/5742):** Abschnitt `.mq-sum`: „Runde beendet“, große Prozentzahl in Cobalt, „15 von 20 richtig“, Tabelle „Auswertung nach Fächern“ (Text 4 / 4), bei Prüfung darunter ALLE falschen Fragen ausgeklappt (auf dem Handy schnell 2–3 Bildschirmhöhen), Knöpfe „Auswahl ändern“ / „Neue Runde“. Es fehlen: Einordnung des Ergebnisses, Teilen, gezielter nächster Schritt (schwächstes Fach), Brücke zu Lexikon und Shorts. Kein Teilen-Code im Header vorhanden (geprüft: kein navigator.share).

**Vorschlag:**
1. **Ergebnis-Kopf in Night** (wie Rubrik-Kasten/Fuß): Fortschrittsring (conic-gradient Baby auf Night) mit „75 %“ und „15 von 20“, Kicker „Prüfung · 20 Fragen · gemischt“, ermutigende Einordnung in 4 Stufen (≥ 90 % „Ausgezeichnet“, ≥ 75 % „Sehr solide – Examensniveau in Reichweite“, ≥ 50 % „Gute Basis“, darunter „Guter Start – Wiederholen lohnt sich“; nie abwertend), Satz „Stark in … Am meisten bringt jetzt eine Runde …“, Plaketten „x Fächer fehlerfrei“ / „Bestwert in diesem Browser“ (nur localStorage `maQuizBest_<lang>`, keine Daten an Server).
2. **Teilen-Leiste:** „Ergebnis teilen“ (Web Share API des Geräts – auf dem Handy WhatsApp, Mail usw. ohne fremde Skripte/Buttons, keine Cookies); Rückfall am Desktop: „Link kopieren“ (Clipboard) mit Bestätigung. Text: „Ich habe im Medizin-Quiz von Medizin Aktuell 15 von 20 Fragen richtig (75 %). Schaffst du mehr?“ + https://medizin-aktuell.eu/medizin-quiz/?utm_source=quiz_share&utm_medium=social&utm_campaign=ergebnis (EN: /en/medical-quiz/, „I scored … Can you beat it?“). Hinweiszeile: „Geteilt wird nur Ergebnis + Link – keine Daten über Sie.“
3. **„Schwächstes Fach üben: <Fach>“** – startet direkt eine neue Runde nur mit diesem Fach (gleiche Schwierigkeit).
4. **Fächer als Balken** statt Text-Tabelle (Sky→Cobalt; Fächer < 70 % in Bernstein #C9741B mit Text #8A4B0B, 7,1:1), sortiert stark → schwach; Zahlen bleiben als Text sichtbar.
5. **Kasten „Weiterlernen“:** bis zu 2 Begriffe aus der Wiederholungsliste (Link „Im Lexikon nachschlagen“ = Lexikon-Suche nach der richtigen Antwort, nur wenn ≤ 4 Wörter), Lexikon-Bereich des schwächsten Fachs (Zuordnungstabelle Fach → Bereichscode im Skript, z. B. pha → am, inn → hk/sw, der → ha, not → no), „Shorts auf YouTube abonnieren“ (Kanal-Link, kein eingebettetes Skript).
6. **Wiederholungsliste eingeklappt** als `<details>` „5 Fragen zum Wiederholen – mit Erklärung“ (Inhalt unverändert).
7. Handy: Ring oben zentriert, Knöpfe volle Breite, Kasten unter den Balken.

**Technik (nach Freigabe):**
- Markup: in `.mq-sum` (Seiten 5743 + 5742 per wp_replace_in_page, expected_count 1) leere Hüllen `.mr`, `.mr-share`, `.mr-cols` (`.mr-bars`, `aside.mr-learn`), `details.mr-rev` ergänzen; `.mq-big`/`.mq-sumline`/`.mq-tab` bleiben als Fallback verborgen im DOM (kein Ausfall ohne neues JS).
- JS: in `ma-quiz-js` (Header 2386) die Funktion `next()`-Endteil erweitern (alle Texte per textContent, kein innerHTML mit Fragetext): Stufe, Ring `--p`, Balken `--w`, Bestwert, Teilen (`navigator.share` → sonst `navigator.clipboard.writeText` → sonst Link markieren), schwächstes Fach (`selS={k:1}; build()`), Weiterlernen-Links. DE/EN-Texte in die vorhandenen Objekte DE/EN. quiz_v2_gen.py im Projekt nachziehen.
- CSS: Abschnitt „ma-quiz-result“ in `ma-quiz-css` (vollständige Nachbildung lokal: scratchpad/qz/mock.html). Auszug:
```css
.mr{display:grid;grid-template-columns:auto 1fr;gap:clamp(18px,3vw,34px);align-items:center;padding:clamp(20px,3vw,30px);margin:calc(-1*clamp(18px,3.2vw,32px)) calc(-1*clamp(18px,3.2vw,32px)) 0;border-radius:var(--ma-r) var(--ma-r) 0 0;background:radial-gradient(120% 140% at 0% 0%,#123E63 0,var(--ma-night) 55%);color:#E6EEF6}
.mr-ring{width:clamp(118px,15vw,148px);aspect-ratio:1;border-radius:50%;background:conic-gradient(var(--ma-baby) 0 calc(var(--p)*1%),rgba(143,214,255,.16) 0);-webkit-mask:radial-gradient(circle,transparent 58%,#000 59%);mask:radial-gradient(circle,transparent 58%,#000 59%)}
.mr-kick{font:600 .7rem var(--ma-display);letter-spacing:.16em;text-transform:uppercase;color:var(--ma-baby)}
.mr-h{font:600 clamp(1.25rem,2.4vw,1.6rem)/1.25 var(--ma-display);color:#fff;text-wrap:balance}
.mr-p{font-size:.95rem;line-height:1.55;color:#C9D8E6;max-width:46ch}
.mr-share{display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:16px 0 4px;border-bottom:1px solid var(--ma-hair)}
.mr-cols{display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(18px,3vw,32px)}
.mr-bars i{grid-column:1/-1;height:8px;border-radius:8px;background:var(--ma-hair);overflow:hidden}
.mr-bars i::before{content:"";display:block;height:100%;width:var(--w);background:linear-gradient(90deg,var(--ma-sky),var(--ma-cobalt))}
.mr-bars li.weak i::before{background:linear-gradient(90deg,#E8A33A,#C9741B)}
.mr-learn{background:var(--ma-bg);border-radius:14px;padding:16px 18px;box-shadow:var(--ma-ring)}
details.mr-rev{margin-top:20px;border-radius:14px;box-shadow:var(--ma-ring);padding:0 18px}
@media (max-width:640px){.mr{grid-template-columns:1fr;justify-items:center;text-align:center}.mr-cols{grid-template-columns:1fr}.mr-share .mq-btn{flex:1 1 100%}}
```

**Barrierefreiheit:** Ergebnis-Kopf `role="status"` (wird vorgelesen), Ring `aria-hidden` (Zahl steht als Text daneben), Überschrift h2 mit `aria-labelledby` an der Karte, Fokus nach Rundenende auf die Überschrift; Balken zusätzlich mit Zahl (Farbe nicht einziges Merkmal); `<details>` nativ per Tastatur. Kontraste: Weiß auf Night 15:1, #C9D8E6 auf Night ≈ 10:1, Baby-Kicker 9,3:1, Ink/Weiß ≥ 14:1, Bernstein-Text 7,1:1. Keine Animation außer optionalem Ring-Aufbau (bei `prefers-reduced-motion` aus).

**Datenschutz/HWG:** Kein Tracking-Pixel, keine Social-Plugins, keine Übermittlung des Ergebnisses an den Server; UTM-Parameter nur im geteilten Link (GA4 läuft ohnehin nach Einwilligung). Einordnungstexte beziehen sich auf Lernstand, nicht auf Gesundheit; Hinweis „dient der Bildung“ bleibt.

**Nutzen:** Jede beendete Runde wird zu einer Einladung an Kommilitonen/Kolleginnen („Schaffst du mehr?“) – messbar über utm_source=quiz_share. „Schwächstes Fach üben“ und „Weiterlernen“ halten Besucher länger auf der Seite (mehr Seiten je Besuch, Lexikon-Einstiege) und führen zum YouTube-Abo. Die Auswertung wirkt wie ein hochwertiges Lern-Tool statt wie eine Tabelle.

**Prüfung nach Umsetzung:** DE + EN, Modus Üben und Prüfung, 100 % (keine Wiederholungsliste), 0 %, ein einziges Fach, Teilen auf Handy (Share-Dialog) und Desktop (Kopieren), localStorage gesperrt (privates Fenster – kein Fehler, nur ohne Bestwert); `wp_verify_rendered_page` + Cache leeren; Undo-Token notieren. Vergleichsbild: Chat 06.11.2026 (vergleich_quiz_ergebnis_2026-11-06.png).


---

## Entwurf 07.11.2026 (Abend) – Facebook-Link-Beitrag des Tages (Wachstum)

**Ausgangslage (07.11.2026, 19:13, Daten bis 06.11.):** Am 06.11. kamen **15 Sitzungen über Facebook** (facebook.com 7, m.facebook.com 8) – die stärkste echte Besucherquelle bisher. Fast alle landeten auf „Die Medizin in 15 Jahren (2041)“ (EN-Fassung 7 + 4 fbclid-Aufrufe, DE-Fassung 7). Der Facebook-Reel desselben Tages hatte dagegen nur **2 Aufrufe** (FBEV22), die Seite hat 88 Follower und gewinnt keine neuen (FBEV47 = 0). Google liefert noch kaum Klicks (66 Impressionen, 1 Klick in 28 Tagen, Ø-Position 55). Fazit: Facebook-Nutzer klicken auf **Link-Beiträge mit Vorschaubild**, Reels allein bringen (noch) keine Website-Besuche. Aktuell wird auf Facebook nur der Reel ausgespielt; Link-Beiträge entstehen nicht regelmäßig.

**Vorschlag:** Mo–Sa um 12:00 ein **„Beitrag des Tages“ als Facebook-Link-Post** über Metricool (zusätzlich zu den Reels um 18:00 bzw. 12:30 – Abstand ≥ 4 h, daher Link-Post um 11:30 an Tagen mit Laser-Reel).
- **Aufbau (max. ca. 400 Zeichen):** 1 Hook-Frage („Wie sieht das Krankenhaus im Jahr 2041 aus?“) · 2 Kernsätze mit einer konkreten, belegten Zahl/Tatsache aus dem Beitrag · 1 Frage an die Leser (fördert Kommentare) · Link zur **DE-Fassung** mit `?utm_source=facebook&utm_medium=social&utm_campaign=beitrag_des_tages` (Link-Vorschau mit Titelbild zieht Facebook automatisch aus Rank Math/Open Graph) · Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung.“ · 2–3 Hashtags.
- **Reihenfolge der Beiträge (datenbasiert):** (1) die heute per SEO-Bestand verbesserten Seiten mit Google-Sichtbarkeit – Casgevy/Beta-Thalassämie (Pos. 5), Casgevy für Kinder (5), Angiosom (9), Ader veröden (11), Bennett-/Rolando-/Winterstein-Fraktur (1) – echte Besuche und Verweildauer unterstützen die frühe Platzierung; (2) Beiträge mit bewiesener Facebook-Wirkung (Zukunft der Medizin 2031/2036, Denervierung nach Wilhelm, Ärzte ohne Grenzen Aachen – regionaler Bezug); (3) neue Mythos-Checks (Mo/Mi/Fr) und Wochenrückblick (So, dann ausnahmsweise auch sonntags).
- **Kennzeichnung:** Eigene Inhalte, keine Werbung → kein „Anzeige“ nötig; keine bezahlte Bewerbung („Beitrag bewerben“ NICHT nutzen, kein Geld).

**Was Claude nach Freigabe übernimmt:** Texte für 12 Beiträge (2 Wochen) schreiben und per Metricool `createScheduledPost` (Netzwerk nur Facebook, Typ Link-Post) einplanen; vorher Open-Graph-Bild/Titel der 12 Seiten mit wp_get_seo_meta prüfen; danach jede Woche automatisch nachplanen (in diesen 6-h-Bericht integrierbar: Sonntagabend-Lauf plant die neue Woche). Bericht ergänzt um „Besuche über Facebook (utm_campaign=beitrag_des_tages)“ und Klicks je Beitrag (Metricool FBPO-Metriken, sofern verfügbar).

**Was Dr. Atalay selbst tun müsste:** nichts Pflichtiges. Optional (große Wirkung, 1 Min./Woche): 1–2 Beiträge pro Woche von der Seite „Medizin Aktuell“ im **eigenen Facebook-Profil teilen** oder in passende Fachgruppen (nur wo erlaubt) – das war vermutlich der Auslöser der 15 Besuche am 06.11. Zur Umsetzung „Vorschlag freigeben“ schreiben.

**Erwarteter Effekt (Schätzung, keine Garantie):** Wenn jeder Link-Post nur ein Drittel der Wirkung vom 06.11. erreicht (≈ 5 Besuche), sind das ≈ 120–150 zusätzliche echte Besucher/Monat – rund 25–30 % des Meilensteins 500 bis Ende November, ohne neuen Inhalt. Messbar ab Tag 1 über utm_campaign. Nebeneffekt: Kommentare und Teilen erhöhen die organische Reichweite der Seite und damit auch der Reels. Nach 2 Wochen auswerten: Beitragsarten mit den meisten Klicks bevorzugen, schwache Formate streichen.

**Aufwand:** Claude ca. 1 Lauf (12 Texte + Einplanung), danach ca. 10 Min. je Woche automatisch. Dr. Atalay 0 Min. (optional 1 Min./Woche teilen).

**Regeln/Risiken:** HWG (keine Heilversprechen, keine Werbung für Anbieter/Präparate, Wirkstoffe nur sachlich), keine Vorher-nachher-Bilder, keine Patientenfotos, Bilder nur aus der eigenen Mediathek (Open Graph). Kein Clickbait ohne Einlösung im Beitrag. Kommentare gelegentlich prüfen (Hinweis im Bericht bei neuen Kommentaren). Häufigkeit max. 1 Link-Post/Tag, damit die Seite nicht als Spam wahrgenommen wird.


---

## Entwurf 09.11.2026 – Serien-Navigation: Serien-Leiste oben + „Nächster Teil“-Karte (Design)

**Warum jetzt:** Facebook ist die stärkste echte Quelle (7 Tage: 42 Sitzungen über facebook.com/m.facebook.com; 08.11.: 15 von ca. 20 echten Besuchen). Die Besucher landen fast immer auf **Serienteilen** (08.11.: „Geschichte des Lasers 2“ DE+EN 12 Sitzungen inkl. fbclid, „KI in der Pathologie“ DE+EN 18) – und gehen wieder: Absprungrate 7 Tage 82 %, Ø-Sitzungsdauer 15–24 s. Es gibt inzwischen mehrere echte Serien (Geschichte des Lasers 1–5, Laser & KI 1–4, Zukunft der Medizin 2031/2036/2041/2076, Mythos-Check), aber man sieht es den Beiträgen kaum an.

**Ist-Stand (gelesen 09.11.2026, Beitrag 12316 „Geschichte des Lasers (2)“):** Die Serie wird nur am Ende in einem Fließtext-Absatz genannt – nach der FAQ, vor „Weiterlesen“: „**Serie „Geschichte des Lasers“:** Zurück zu Teil 1 … · Teil 2 … (dieser Beitrag) · Weiter zu Teil 3 …“. Auf dem Handy werden daraus 5–6 Zeilen Linktext. Oben im Beitrag kein Hinweis auf die Serie (nur im Lead-Satz „Teil 2 unserer Serie“), kein Fortschritt, keine Vorschau des nächsten Teils, kein Überblick über alle Teile. „Weiterlesen“ ist ebenfalls eine Zeile Linktext. Schlagwort je Serie vorhanden (z. B. „Serie: Geschichte des Lasers“, ID 1129, Slug serie-geschichte-des-lasers).

**Vorschlag:**
1. **Serien-Leiste über dem Titel:** Kicker „SERIE“ + „Geschichte des Lasers · Teil 2 von 5“ + Fortschrittsbalken aus 5 Segmenten (gelesen = Sky→Cobalt, aktuell = Night, offen = #C6DBEB); Leiste verlinkt auf die Schlagwortseite der Serie. Handy: Segmente in voller Breite unter dem Text.
2. **„Nächster Teil“-Karte am Ende (Night-Fläche):** Titelbild des nächsten Teils (16:10, links bzw. auf dem Handy oben), Kicker „Weiter in der Serie · Teil 3“, Titel, 1 Satz Anreißer (Rank-Math-Beschreibung bzw. Auszug), weißer Knopf „Teil 3 lesen · ca. 6 Min. →“ (Lesezeit aus Wortzahl). Beim letzten Teil stattdessen „Serie abgeschlossen – nächste Serie: Laser & KI“.
3. **Alle Teile als nummerierte Liste** (01–05, Stil wie Quellenliste) mit „Sie lesen“ und „✓ gelesen“ (nur localStorage im Browser, keine Daten an den Server; ohne Speicher einfach ohne Haken).
4. **„Weiterlesen“ als Chips** (Laser-Medizin, Augenlaser, Gefäßlaser, Laser-Grundlagen, verwandte Serie) statt Linkzeile.
5. EN-Seiten: „Series“, „Part 2 of 5“, „Next in the series“, „Read part 3 · approx. 6 min →“, „You are reading“, „✓ read“; Serien-Schlagwort der EN-Fassung bzw. EN-Partner über ma_translation_of.

**Technik (nach Freigabe, ohne Eingriff in die Beitragsinhalte):**
- Skript `ma-series-js` im Header 2386: nur auf `.single`; erkennt Serien-Schlagwort (Slug beginnt mit `serie-`) über die Body-Klasse `tag-serie-…`; holt per REST `/wp-json/wp/v2/tags?slug=…&_fields=id,link,count` und `/wp/v2/posts?tags=ID&per_page=20&orderby=date&order=asc&_fields=id,title,link,excerpt,featured_media,_links&_embed=wp:featuredmedia`; Reihenfolge = Teilnummer im Titel „(n)“, sonst Datum. Befüllt Leiste und Karte per `textContent`/`createElement` (kein innerHTML mit Fremdtext). Der bestehende Serien-Absatz bleibt im HTML und wird nur bei erfolgreichem Aufbau per Klasse ausgeblendet → ohne JavaScript / bei REST-Fehler bleibt der heutige Zustand (kein Ausfall).
- Der Absatz „Serie …“ und „Weiterlesen“ werden über `p > strong:first-child` mit Text „Serie“/„Weiterlesen“ erkannt; Weiterlesen-Links werden in Chips umgebaut (gleiche Links, gleiche Reihenfolge).
- CSS-Abschnitt „ma-series“ in „ma-design“ (vollständige Nachbildung lokal: scratchpad/sn/mock.html). Auszug:
```css
/* ===== Serien-Navigation (Vorschlag 09.11.2026) ===== */
.ma-sbar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:0 0 14px;padding:10px 14px;border-radius:12px;background:#EAF5FD;box-shadow:inset 0 0 0 1px #C6DBEB;color:var(--ma-ink)!important;text-decoration:none!important}
.ma-sbar b{font:600 .7rem var(--ma-display);letter-spacing:.16em;text-transform:uppercase;color:#0F4C7E}
.ma-sbar-dots{display:flex;gap:6px;margin-left:auto}.ma-sbar-dots i{width:26px;height:6px;border-radius:6px;background:#C6DBEB}
.ma-sbar-dots i.on{background:linear-gradient(90deg,var(--ma-sky),var(--ma-cobalt))}.ma-sbar-dots i.cur{background:var(--ma-night)}
.ma-snext{display:grid;grid-template-columns:200px 1fr;border-radius:16px;overflow:hidden;background:var(--ma-night);color:#E6EEF6!important;margin:24px 0 14px;text-decoration:none!important}
.ma-snext img{width:100%;height:100%;object-fit:cover;aspect-ratio:16/10}
.ma-snext-tx{padding:18px 22px}.ma-snext small{font:600 .7rem var(--ma-display);letter-spacing:.16em;text-transform:uppercase;color:var(--ma-baby)}
.ma-snext h3{font:600 1.2rem/1.3 var(--ma-display);color:#fff;margin:.35em 0}.ma-snext p{font-size:.92rem;color:#C9D8E6;margin:0 0 .8em}
.ma-snext .ma-btn{display:inline-block;background:#fff;color:var(--ma-night);font-weight:700;padding:10px 16px;border-radius:999px}
.ma-snext:focus-visible{outline:3px solid var(--ma-baby);outline-offset:3px}
.ma-sparts{list-style:none!important;margin:0 0 16px!important;padding:0!important;border-radius:14px;box-shadow:0 0 0 1px var(--ma-hair);counter-reset:s}
.ma-sparts li{counter-increment:s;display:flex;gap:12px;align-items:center;padding:11px 16px!important;margin:0!important;border-top:1px solid var(--ma-hair);font-size:.93rem}
.ma-sparts li:first-child{border:0}.ma-sparts li::before{content:counter(s,decimal-leading-zero);font:700 .75rem var(--ma-display);color:var(--ma-sky);width:22px}
.ma-sparts li[aria-current]{background:var(--ma-bg);font-weight:700}
.ma-schips{display:flex;flex-wrap:wrap;gap:8px}.ma-schips a{padding:.45em .95em;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px #C6DBEB;font-size:.82rem;color:var(--ma-ink)!important;min-height:32px}
@media (max-width:600px){.ma-snext{grid-template-columns:1fr}.ma-snext img{aspect-ratio:21/9}.ma-sbar-dots{margin-left:0;width:100%}.ma-sbar-dots i{flex:1}.ma-snext .ma-btn{display:block;text-align:center;min-height:44px}}
```

**Barrierefreiheit:** Leiste als `<nav aria-label="Serie">` (EN „Series“), Segmente `aria-hidden` (Text „Teil 2 von 5“ trägt die Info), aktueller Teil `aria-current="page"`, Karte ist ein einziger Link mit sichtbarem Fokus, Bild `alt=""` (Titel steht daneben). Kontraste: #0F4C7E auf #EAF5FD 7,6:1, Weiß auf Night 15:1, #C9D8E6 auf Night ≈ 10:1, Baby-Kicker 9,3:1, Ink auf Weiß ≥ 14:1, „✓ gelesen“ #0E5A3A 7,4:1. Tippflächen Handy ≥ 44 px. Keine Animation.

**Nutzen:** Wer über Facebook auf Teil 2 landet, sieht sofort, dass es eine Serie ist, und bekommt am Ende einen klaren, attraktiven nächsten Schritt statt einer Linkzeile. Ziel: mehr Seiten je Besuch und geringere Absprungrate (heute 82 %), längere Verweildauer (Qualitätssignal für Google und AdSense-Prüfung). Funktioniert automatisch für jede künftige Serie mit Schlagwort `serie-…`.

**Prüfung nach Umsetzung:** Laser Teil 1 (kein „zurück“), Teil 2, Teil 5 (letzter Teil), EN-Teil 2, Laser & KI (3), ein Beitrag ohne Serie (keine Änderung), Handy 400 px; localStorage gesperrt (privates Fenster); REST-Fehler simulieren (alter Absatz bleibt sichtbar); `wp_verify_rendered_page` + Cache leeren; Undo-Token notieren. Vergleichsbild: Chat 09.11.2026 (vergleich_serien_navigation_2026-11-09.png).


---

## Entwurf 12.11.2026 – Werte-Deuter Blutdruck DE/EN: „Was bedeutet mein Blutdruckwert?“ (Wachstum)

**Ausgangslage (12.11.2026, Search Console 15.10.–11.11.):** 68 Impressionen, 1 Klick, Ø-Position 61,9. Auffällig: Schon im kleinen sichtbaren Ausschnitt (nur Begriffe „1…“ bis „ak…“) stehen **sechs Suchanfragen, die nur aus einem Blutdruck-Wertepaar bestehen** – „133/51 blood pressure“ (Pos. 22), „260/90 blood pressure“ (21), „120/52 blood pressure meaning“ (32), „102/38 blood pressure“ (33), „13 8 blood pressure“ (35) und „125 87 blutdruck“ (88). Dazu „173 cm 70 kg bmi“ (65) sowie „54 mmol“ (35) und „61 mmol/mol hba1c“ (41). Google zeigt dafür bisher die Hypotonie-Seite (14387/14391, am 09.11. per SEO-Bestand verbessert) bzw. den HbA1c-Umrechner – beide beantworten aber nicht direkt „Was bedeutet genau **mein** Wert?“. Solche Wert-Suchen sind ein großes, ganzjährig stabiles Suchfeld (Menschen tippen ihr Messergebnis ein), und es gibt bisher keine eigene Zielseite dafür. Echte Besucher kommen derzeit fast nur über Facebook (7 Tage ≈ 93 Sitzungen) – Google ist der Hebel, der für den Meilenstein 500/Monat noch fehlt.

**Vorschlag:** Eine neue, ausführliche Hub-Seite je Sprache:
- **DE:** „Blutdruckwerte richtig deuten: Was bedeutet mein Wert?“ (Vorschlag Slug `/blutdruckwerte-deuten/` bzw. als Gesundheitsrechner-Unterseite, je nach bestehender Struktur)
- **EN:** „Blood Pressure Reading Meaning: What Does My Number Mean?“ (`/en/blood-pressure-reading-meaning/`)

**Inhalt (nach BAUSTEINE.md Abschnitt 0):**
1. **Werte-Deuter oben:** zwei Eingabefelder (oberer/unterer Wert) + Knopf „Einordnen“ → Ergebnis-Kasten mit Kategorie nach **ESC-Leitlinie 2024** (nicht erhöht · erhöht · Hypertonie; zusätzlich Hinweis bei niedrigen Werten), Puls­druck (Differenz) und je 1 Satz „Was heißt das?“. Erkennt auch die in Südeuropa/Türkei übliche **cmHg-Schreibweise „13/8“ = 130/80 mmHg** (erklärt die Suche „13 8 blood pressure“). Funktioniert nach dem Muster der bestehenden Gesundheitsrechner (HbA1c-Umrechner 10858/10879); ohne JavaScript bleibt die Tabelle nutzbar.
2. **Kurz gesagt (40–60 Wörter)** + „Auf einen Blick“.
3. **Tabelle häufig gesuchter Wertepaare** (z. B. 120/52, 133/51, 102/38, 125/87, 140/90, 160/100, 260/90) mit Einordnung in Worten – keine Diagnose, keine Therapieempfehlung.
4. Abschnitte: **„Nur der untere Wert ist niedrig“** (isolierte diastolische Hypotonie, Link Hypotonie-Seite), **„Große Differenz zwischen oberem und unterem Wert“** (Pulsdruck), **„Richtig messen“** (Ruhe, Manschette, Mittelwert mehrerer Messungen), **„Wert ≥ 180/110“**.
5. **„Wann zum Arzt?“ (ma-warn):** Werte ≥ 180/120 mit Brustschmerz, Atemnot, Sehstörung, Lähmung, Sprachstörung → 112; anhaltend erhöhte Werte → hausärztliche Abklärung; niedrige Werte mit Ohnmacht → Abklärung.
6. **FAQ (ma-faq, 4 echte Suchfragen):** „Ist 120/52 gefährlich?“, „Was bedeutet 13/8 beim Blutdruck?“, „Welcher Wert ist wichtiger, oben oder unten?“, „Ab wann ist Blutdruck zu hoch?“
7. Interne Links: Hypotonie-Seite, Lexikon Hypertonie/Blutdruck, Gesundheitsrechner, Quiz. Quellen: ESC-Leitlinie 2024 (DOI), Deutsche Hochdruckliga, NHS (EN) – nur vorher geprüfte URLs.
8. Rank Math: DE „Blutdruckwerte deuten: Was bedeutet mein Wert? | Medizin Aktuell“, Fokus „Blutdruckwerte“; EN „Blood Pressure Reading Meaning: Chart & Checker | Medizin Aktuell“, Fokus „blood pressure reading meaning“; Beschreibung mit Beispielwerten.

**Danach (gleiches Muster, je 1 Lauf):** „BMI-Tabelle nach Größe und Gewicht“ (Suche „173 cm 70 kg bmi“) und HbA1c-Werte-Tabelle (bereits teilweise im Umrechner, nur Einstiegsabsatz + Link).

**Was Claude nach Freigabe übernimmt:** Recherche und Quellenprüfung, Texte DE + EN, Seiten anlegen (wie SEO-Bestand-Lauf: Entwurf → Rank Math → Meta ma_lang/ma_translation_of → veröffentlichen), Werte-Deuter nach Muster der vorhandenen Rechner einbauen, interne Links von Hypotonie-Seite und Gesundheitsrechner-Übersicht setzen, wp_verify_rendered_page, Eintrag in SEO-BESTAND-PROTOKOLL.md, Wirkungskontrolle nach 14 Tagen im Tagesbericht. Aufwand ca. 1 Lauf (kann auch in den täglichen SEO-Bestand-Lauf übernommen werden).

**Was Dr. Atalay selbst tun müsste:** nichts außer „Vorschlag freigeben“. Optional: kurzer fachlicher Blick auf die Einordnungs-Tabelle nach Veröffentlichung.

**Erwarteter Effekt (Schätzung, keine Garantie):** Die Hypotonie-Seite rankt für diese Wertepaare bereits auf Platz 21–35, obwohl sie nicht darauf zugeschnitten ist – eine passende Seite hat realistische Chancen auf Seite 1 für viele Wertekombinationen (Long Tail, DE und EN). Erste Wirkung nach 2–4 Wochen in der Search Console messbar (Impressionen der Wert-Suchen, Position < 15). Nebeneffekt Monetarisierung: Werkzeug-Seiten mit hohem Nutzwert werden oft mehrfach besucht und gelten als eigenständiger Inhalt – positiv für die AdSense-Prüfung (Anzeigen später nur gekennzeichnet als „Anzeige“).

**Regeln/Risiken:** Keine individuelle Diagnose, kein Symptom-Checker-Versprechen – Ergebnistext immer „Einordnung nach Leitlinie, ersetzt keine ärztliche Beurteilung“; Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung.“ HWG (keine Präparate, keine Heilversprechen). Keine Google-Fonts, Eingabe barrierefrei (sichtbare Labels, `inputmode="numeric"`, Ergebnis mit `role="status"`, Farbe nie einziges Merkmal). Keine Daten werden gespeichert oder gesendet. Kein Geld nötig.


---

## Entwurf 16.11.2026 – Beitragskarten auf Startseite und Archiven: eine Rubrik-Plakette, ganze Karte klickbar, Handy als kompakte Liste (Design)

**Warum jetzt:** Die Startseite ist weiter die meistbesuchte Seite (7 Tage: 21 Sitzungen), und Besucher aus Facebook landen auf Beiträgen und gehen über die Startseite bzw. Rubrikseiten weiter. Absprungrate 7 Tage 77,5 %, Ø-Sitzungsdauer 18 s – jede Karte, die schneller erfassbar ist, zählt. Karten wurden bisher noch nicht vorgeschlagen (nur Aufmacher/Slider 31.10.).

**Ist-Stand (gelesen 16.11.2026, Template lancr//home, Zusatz-CSS 2465):** Raster `.ma-grid` (Query 12, 10 Beiträge, 2 Spalten in 68 %-Spalte). Je Karte: Titelbild 16:9 (isLink), `post-terms` Kategorie, Titel h3, Auszug 22 Wörter (3 Zeilen), Datum. Probleme:
1. **Kategorie-Zeile listet alle Rubriken** kommagetrennt in 0,78rem („Aktuelle Nachrichten, KI in der Medizin, Laser-Medizin“), auf dem Handy oft zweizeilig; „Aktuelle Nachrichten“ steht fast überall und sagt nichts.
2. **Beiträge ohne Titelbild** (z. B. Lexikon-nahe Beiträge, ältere Handchirurgie-Beiträge) erzeugen eine Karte ohne Bild – das Raster springt, die Nachbarkarte ist doppelt so hoch.
3. Nur Bild und Titel sind Links; Datum unten steht unterschiedlich hoch (keine Fußzeile), keine Lesezeit, kein Hinweis „neu“.
4. **Handy:** 10 Karten mit großem 16:9-Bild + 3 Zeilen Auszug = sehr lange Seite (Nachbildung: 4 Karten ≈ 1.540 px; Nachher ≈ 670 px).

**Vorschlag:**
1. **Eine Rubrik-Plakette** auf dem Bild (weiß, Versalien, #0F4C7E): erste Rubrik, die nicht „Aktuelle Nachrichten“/„Medical News“ ist; sonst „Aktuell“. Weitere Rubriken bleiben im Beitrag selbst.
2. **„NEU“-Marke** (Night/Baby) für Beiträge < 48 h.
3. **Bild-Ersatz** bei fehlendem Titelbild: Verlauf #5FB4E8 → Cobalt → #0F4C7E mit Kreuz-Signet (wie Lexikon-Kachel) – gleiche Höhe für alle Karten.
4. **Fußzeile** mit Haarlinie: Datum (ohne Jahr bei aktuellem Jahr) · „6 Min. Lesezeit“ · rechts „Weiterlesen →“; per `margin-top:auto` immer auf gleicher Höhe.
5. **Ganze Karte klickbar** (Titel-Link mit `::after`-Fläche; kein verschachtelter Link), leichtes Anheben + Sky-Rand bei Hover, deutlicher Fokusrahmen.
6. **Handy ≤ 600 px:** kompakte Liste – 104 px-Bildstreifen links, Rubrik-Kicker, Titel, Datum · Lesezeit; Auszug ausgeblendet. Halbiert die Scrollstrecke, mehr Beiträge auf einen Blick.
7. Gilt für `.ma-grid` (Startseite, Rubrik-/Schlagwortseiten, EN-Startseite), nicht für Suchergebnisse (eigener Vorschlag 05.11.).

**Technik (nach Freigabe):**
- CSS-Abschnitt „ma-cards“ im Zusatz-CSS 2465 (ersetzt den Block „Karten im Raster“). Kern:
```css
/* ===== Beitragskarten (Vorschlag 16.11.2026) ===== */
body .ma-grid .wp-block-post-template>li{position:relative;display:flex;flex-direction:column;padding:0!important;background:#fff;border-radius:18px;box-shadow:0 0 0 1px var(--ma-hair),0 14px 30px -24px rgba(11,34,54,.45);overflow:hidden;transition:transform .2s,box-shadow .2s}
body .ma-grid .wp-block-post-template>li:hover{transform:translateY(-3px);box-shadow:0 0 0 1px var(--ma-sky),0 22px 40px -26px rgba(11,34,54,.55)}
body .ma-grid .wp-block-post-template>li:focus-within{outline:3px solid var(--ma-cobalt);outline-offset:3px}
body .ma-grid .wp-block-post-featured-image{position:relative;margin:0!important;border-radius:0!important}
body .ma-grid .wp-block-post-title a::after{content:"";position:absolute;inset:0;z-index:1}
body .ma-grid .taxonomy-category{position:absolute;left:12px;top:12px;z-index:2;margin:0!important}
body .ma-grid .taxonomy-category a{display:none}
body .ma-grid .taxonomy-category .wp-block-post-terms__separator{display:none}
body .ma-grid .taxonomy-category a.ma-prim{display:inline-block;padding:.32em .8em;border-radius:999px;background:rgba(255,255,255,.94);font:600 .72rem var(--ma-display);letter-spacing:.06em;text-transform:uppercase;color:#0F4C7E!important}
body .ma-grid .ma-noimg{aspect-ratio:16/9;background:var(--ma-ic-lex-w) center/40px no-repeat,linear-gradient(135deg,#5FB4E8,var(--ma-cobalt) 60%,#0F4C7E)}
body .ma-grid .wp-block-post-title,body .ma-grid .wp-block-post-excerpt{padding:0 20px}
body .ma-grid .wp-block-post-title{margin:16px 0 8px!important;text-wrap:balance}
body .ma-grid .wp-block-post-date{margin:auto 20px 18px!important;padding-top:12px;border-top:1px solid var(--ma-hair);font-size:.82rem;color:var(--ma-slate)}
@media (max-width:600px){
 body .ma-grid .wp-block-post-template>li{display:grid;grid-template-columns:104px 1fr;grid-template-rows:auto auto 1fr;border-radius:14px}
 body .ma-grid .wp-block-post-featured-image,body .ma-grid .ma-noimg{grid-row:1/4;height:100%}
 body .ma-grid .wp-block-post-featured-image img{height:100%!important;aspect-ratio:auto!important}
 body .ma-grid .taxonomy-category{position:static;grid-column:2;padding:12px 14px 0}
 body .ma-grid .taxonomy-category a.ma-prim{padding:0;background:none;font-size:.68rem}
 body .ma-grid .wp-block-post-excerpt{display:none}
 body .ma-grid .wp-block-post-title{grid-column:2;margin:4px 0 6px!important;padding:0 14px;font-size:1rem!important}
 body .ma-grid .wp-block-post-date{grid-column:2;margin:0 14px 12px!important;padding:0;border:0;font-size:.76rem}
}
@media (prefers-reduced-motion:reduce){body .ma-grid .wp-block-post-template>li{transition:none}body .ma-grid .wp-block-post-template>li:hover{transform:none}}
```
- Kleines Skript `ma-cards-js` (Header 2386, nur wenn `.ma-grid` vorhanden): wählt je Karte die Haupt-Rubrik (Klasse `ma-prim` auf den ersten Link ≠ Aktuelle Nachrichten/Medical News, sonst ersten), setzt „NEU“ (< 48 h aus `time[datetime]`), fügt bei fehlendem Titelbild ein `<div class="ma-noimg" aria-hidden="true">` ein, hängt „Weiterlesen →“ (EN „Read more →“) an. Alles per `createElement`/`textContent`. Ohne JS: Karte bleibt nutzbar (dann alle Rubriken ausgeblendet außer keiner – Fallback: `:first-of-type` per CSS sichtbar machen).
- **Lesezeit:** braucht die Wortzahl; ohne PHP nicht sparsam möglich. Option A (empfohlen): kleines WPCode-PHP-Snippet `render_block_core/post-date` ergänzt „· x Min. Lesezeit“ (Wörter/200, nur im Frontend, nur in Query-Schleifen). Option B: Lesezeit weglassen.
- Prüfung: Startseite DE/EN, /category/ki-in-der-medizin/, /tag/crispr/, Seite 2, Beitrag ohne Titelbild, Handy 400 px, Tastatur (Tab → Fokusrahmen um ganze Karte), `wp_verify_rendered_page` + Cache leeren; Undo über Customizer-Revision.

**Barrierefreiheit:** Ein Link je Karte (Titel) – Screenreader lesen keinen doppelten Bild-Link mehr vor (Bild-Link per `tabindex="-1"`/`aria-hidden` im Skript); Plakette ist echter Link-Text der Rubrik, aber nicht fokussierbar über der Kartenfläche (z-index 2, eigener Link bleibt erreichbar). Kontraste: #0F4C7E auf Weiß 9,1:1, Slate-Fußzeile 5,9:1, Baby auf Night 9,3:1, Ink-Titel 15:1. Tippfläche Handy = ganze Zeile (≥ 104 px hoch). Keine Bewegung bei `prefers-reduced-motion`.

**Nutzen:** Ruhigeres, hochwertiges Raster wie ein Fachportal; Rubrik auf einen Blick statt Kommaliste; kein „Loch“ bei Beiträgen ohne Bild; auf dem Handy halb so viel Scrollen bis zum zehnten Beitrag – mehr Klicks auf weitere Beiträge (Seiten je Besuch, Absprungrate). Gleiche Wirkung auf Rubrik- und Schlagwortseiten. Vergleichsbild: Chat 16.11.2026 (vergleich_beitragskarten_2026-11-16.png, Nachbildung mit Beispielbildern).

---

## Entwurf 19.11.2026 – Werte-Seite „Körpertemperatur-Tabelle: Ab wann ist es Fieber?“ DE/EN (Wachstum)

**Ausgangslage (19.11.2026, Search Console 22.10.–18.11.):** 112 Impressionen, 6 Klicks, Ø-Position 35,6 (Vorbericht 21.10.–17.11.: 111 / 5 / 40,7). Neben den Blutdruck-Wertepaaren tauchen jetzt **Temperatur-Wertesuchen** auf, fast alle englisch: „39 degrees fever“ (Pos. 6), „40.5 temperature“ (9), „37.2 a fever“ (13). Google zeigt dafür die Fieber-Seiten 6946/6951 (am 17.11. per SEO-Bestand um „39 Grad“ ergänzt) – sie beantworten aber nur einen Wert. Wert-Suchen („Ist 37,8 schon Fieber?“, „39.4 °C“, „102 °F fever“) sind ein großes, ganzjährig stabiles Long-Tail-Feld mit Winter-Spitze (Erkältungs-/Grippesaison beginnt jetzt). Das gleiche Muster ist mit der Blutdruck-Tabelle (14952/14953) bereits umgesetzt; für Temperatur fehlt eine eigene Zielseite. Echte Besucher kommen weiterhin überwiegend aus DE/AT/CH und Facebook; Google-Klicks sind noch einstellig – Werte-Seiten mit Position < 10 sind der schnellste Weg zu mehr Klicks.

**Vorschlag:** Je eine neue Werte-Seite (Lexikon-Begriffsseite, gleiches Format wie Blutdruck-Tabelle):
- **DE:** „Körpertemperatur-Tabelle: Ab wann ist es Fieber?“ – /medizin-lexikon/k/koerpertemperatur-tabelle/ (Eltern K 2867), Fokus „Fieber ab wann“, „Körpertemperatur Tabelle“.
- **EN:** „Body Temperature Chart: When Is It a Fever? (°C/°F)“ – /en/medical-encyclopedia/b/body-temperature-chart/ (Eltern EN „B“ 5574), Fokus „body temperature chart“, „fever temperature“.

**Inhalt (BAUSTEINE.md Abschnitt 0):**
1. **Kurz gesagt (40–60 Wörter):** Normal ca. 36,0–37,5 °C (je nach Messort), erhöht 37,6–38,0 °C, Fieber ab 38,0 °C, hohes Fieber ab ca. 39,0 °C; Messort beeinflusst den Wert.
2. **Tabelle 35,0–42,0 °C in 0,5-Schritten mit °F** (per Skript gerechnet, z. B. 37,2 °C = 99,0 °F; 39,0 °C = 102,2 °F; 40,5 °C = 104,9 °F) und Einordnung in Worten (Untertemperatur · normal · erhöht · Fieber · hohes Fieber · sehr hohes Fieber → ärztlich abklären). Keine Diagnose.
3. **Abschnitt Kinder/Babys:** Schwellen nach NICE NG143 (unter 3 Monate ab 38 °C, 3–6 Monate ab 39 °C ärztlich abklären) – Quelle wurde am 17.11. bereits geprüft.
4. **Abschnitt „Richtig messen“:** rektal / im Ohr / unter der Zunge / in der Achsel – typische Unterschiede qualitativ, ohne unsichere Zahlen.
5. **„Wann zum Arzt?“ (ma-warn):** Fieber mit Nackensteife, Hautausschlag, der beim Glastest nicht verblasst, Atemnot, Verwirrtheit, Krampfanfall → 112; Fieber > 3 Tage oder sehr hohes Fieber → ärztliche Abklärung (Formulierungen aus den geprüften NHS-/NICE-Quellen, nicht kopiert).
6. **FAQ (ma-faq, echte Suchfragen):** „Ist 37,2 schon Fieber?“, „Ist 39 Grad Fieber gefährlich?“, „Ist 40,5 °C gefährlich?“, „Wie rechnet man °C in °F um?“.
7. **Interne Links:** Fieber 6946/6951, Fieberkrampf, Sepsis, Meningitis, Eisenmangel-/Laborwerte-Seiten nur bei Bezug; von 6946/6951 zurück auf die neue Tabelle („Alle Werte in der Tabelle“).
8. **Quellen:** NICE NG143 + NHS „High temperature (fever) in adults“ (beide am 17.11. per WebSearch geprüft); weitere nur nach Prüfung.

**Was Claude nach Freigabe übernimmt:** Texte DE + EN, Tabelle per Python berechnen, Seiten anlegen wie im SEO-Bestand-Lauf (Entwurf → Rank Math → ma_lang/ma_translation_of → veröffentlichen; vorher mit status any + per_page 20 auf Doubletten prüfen), Rücklinks auf 6946/6951, wp_verify_rendered_page, Eintrag in SEO-BESTAND-PROTOKOLL.md, Wirkungskontrolle nach 14 Tagen im Tagesbericht. Aufwand ca. 1 Lauf (kann auch in den täglichen SEO-Bestand-Lauf übernommen werden).

**Was Dr. Atalay selbst tun müsste:** nur „Vorschlag freigeben“ schreiben. Optional: kurzer fachlicher Blick auf die Einordnungsgrenzen nach Veröffentlichung.

**Erwarteter Effekt (Schätzung, keine Garantie):** Die Fieber-Seite steht für drei Temperatur-Suchen bereits auf Platz 6–13, ohne darauf zugeschnitten zu sein; eine passende Werte-Seite hat gute Chancen auf Seite 1 für viele Temperaturwerte (DE + EN, °C und °F). Saisonaler Rückenwind (Winter). Erste Wirkung nach 2–4 Wochen messbar (Impressionen der Temperatur-Suchen, Position < 10, Klicks). Monetarisierung: Nachschlage-Seiten mit hohem Nutzwert werden wiederholt besucht und gelten als eigenständiger Inhalt – positiv für die AdSense-Prüfung (Anzeigen später nur mit „Anzeige“).

**Regeln/Risiken:** Keine individuelle Diagnose, kein Symptom-Checker; Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung.“; keine Medikamenten-/Präparatenamen (HWG), keine Heilversprechen; nichts kopieren; Tabelle barrierefrei (echte `<table>` mit `<th scope>`, Farbe nie einziges Merkmal); keine Google-Fonts, kein Geld.

---

## Entwurf 23.11.2026 – Lexikon-Portal als Wissens-Startseite (Design)

**Warum jetzt:** /medizin-lexikon/ ist in den letzten 7 Tagen (16.–22.11.) die **meistbesuchte Seite** (34 Sitzungen, vor der Startseite mit 32; MonsterInsights), dazu /medizin-lexikon/a/ (11). Das Portal ist das Tor zu 19.249 Kurzbegriffen und 203 ausführlichen Themenseiten – und damit die wichtigste interne Verteilerseite für Google-Einstiege und AdSense-Eindruck („eigenständiger, nützlicher Inhalt“).

**Ist-Stand (gelesen 23.11.2026, Seite 2822, ein wp:html-Block `#ma-lex-portal`):** Intro-Absatz → Suchfeld + Auswahl „Alle Fachgebiete“ → A–Z-Kästchen (30 px, kleine Tippflächen) → leere Trefferliste (JS) → Abschnitt „Ausführlich erklärt“ mit **11 h3-Gruppen als einfache Aufzählungslisten mit 203 Links** (Haut 46, Zahnmedizin 49, Plastische Chirurgie 32, Ästhetische Medizin 29, übrige 4–8). Nachbildung: Seite ≈ 6.200 px hoch (Desktop) bzw. ≈ 6.400 px (Handy) – eine „Linkwand“ ohne Orientierung. Es fehlen: Umfang/Vertrauen (Zahl der Begriffe), „Häufig gesucht“, Brücke zu Werte-Seiten (Blutdruck-Tabelle, Lp(a), HbA1c-Umrechner) und zum Quiz. Darunter 74 Index-JSON-Blöcke (`ma-lex-idx`, ~1,15 MB) – bleiben unangetastet.

**Vorschlag:**
1. **Kopf in Night-Verlauf** (wie Quiz-Ergebnis/Fuß): Brotkrumen, Kicker „Medizin-Lexikon“, H1 „Fachbegriffe verständlich erklärt“, 1 Satz mit Umfang, **großes Suchfeld (50 px) mit Knopf „Suchen“** (bestehendes Formular/JS, nur neu gestaltet; Auswahl „Fachgebiet“ wandert klein unter das Feld), Chips **„Häufig gesucht“** (aus Search Console/GA: Eisenmangel, Bluthochdruck, Vorhofflimmern, Arthritis, Lp(a)-Wert, Neurodermitis, HbA1c), Kennzahlenzeile **19.249 Begriffe · 203 ausführlich erklärt · 26 Fachgebiete · DE/EN** (Zahl per Skript aus dem Index gezählt, nicht fest eingetragen).
2. **A–Z-Leiste**: 38–40 px Tippflächen, beim Scrollen haftend (sticky), Handy waagerecht wischbar.
3. **„Ausführlich erklärt“ als 11 Themenkacheln** (3 Spalten): Icon-Kachel im Lexikon-Verlauf, Titel + „46 Themenseiten“, die 4 wichtigsten Links, „Alle 46 anzeigen →“ klappt die übrigen auf. Handy: Akkordeon (`<details>`), erste Gruppe offen.
4. **Kasten „Werte nachschlagen“** (Blutdruck-Tabelle, Körpertemperatur – falls angelegt, Lp(a)-Wert, HbA1c-Umrechner) + Night-Kasten **„Wissen testen“** → Quiz.
5. EN-Portal 5568 analog („Medical encyclopedia“, „Popular searches“, „Look up values“, „Test your knowledge“).

**Technik (nach Freigabe, ohne Eingriff in Index und Begriffe):**
- Seite 2822: nur den Teil zwischen `<div class="ma-lex" id="ma-lex-portal">` und `<p class="ma-lex-count"` (Intro, Formular, A–Z) per wp_replace_in_page (expected_count 1) durch neues Kopf-Markup ersetzen; Formular-IDs `ma-lex-q`/`ma-lex-area` bleiben → bestehendes Such-Skript funktioniert weiter.
- „Ausführlich erklärt“: jede `<h3>…</h3><ul>` in `<details class="ma-lex-tile" open>`-Kachel mit `<summary>` umbauen (Links unverändert, Marker `<!--MA-FEAT-..-->` bleiben an Ort und Stelle, damit die Tiefen-Läufe weiter einfügen können). Kürzen auf 4 sichtbare Links per CSS (`li:nth-child(n+5)` ausgeblendet bis „Alle anzeigen“ – kleines Skript `ma-lexportal-js` setzt Klasse; ohne JS alle sichtbar).
- CSS-Abschnitt „ma-lex-portal“ im Zusatz-CSS 2465 (Kern):
```css
/* ===== Lexikon-Portal (Vorschlag 23.11.2026) ===== */
.ma-lexhero{background:radial-gradient(120% 160% at 0% 0%,#123E63 0,var(--ma-night) 60%);color:#E6EEF6;border-radius:20px;padding:clamp(22px,3.2vw,36px)}
.ma-lexhero h1{color:#fff;font-family:var(--ma-display);font-size:clamp(1.6rem,3vw,2.15rem);margin:0 0 .3em}
.ma-lexhero .ma-lex-search{height:50px;background:#fff;border-radius:14px;box-shadow:0 18px 40px -24px rgba(0,0,0,.6)}
.ma-lexpop{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.ma-lexpop a{padding:.4em .9em;border-radius:999px;background:rgba(143,214,255,.12);box-shadow:inset 0 0 0 1px rgba(143,214,255,.3);color:#fff!important;font-size:.82rem}
.ma-lexstats{display:flex;gap:26px;margin-top:20px;padding-top:14px;border-top:1px solid rgba(143,214,255,.18);color:#9DB4C8;font-size:.82rem}.ma-lexstats b{display:block;color:#fff;font:700 1.25rem var(--ma-display)}
.ma-lex-az{position:sticky;top:var(--ma-sticky,0);z-index:3;display:flex;justify-content:space-between;gap:4px;padding:10px 12px;margin:18px 0 26px;background:rgba(255,255,255,.92);border-radius:14px;box-shadow:0 0 0 1px var(--ma-hair)}
.ma-lex-az a{flex:1;min-width:32px;height:38px;display:grid;place-items:center;border-radius:9px;font:700 .88rem var(--ma-display);color:var(--ma-night)!important}
.ma-lex-az a:hover,.ma-lex-az a:focus-visible{background:var(--ma-night);color:#fff!important}
.ma-lex-feature .ma-lex-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ma-lex-tile{background:#fff;border-radius:16px;box-shadow:0 0 0 1px var(--ma-hair),0 14px 30px -26px rgba(11,34,54,.45);padding:18px}
.ma-lex-tile summary{display:flex;align-items:center;gap:12px;list-style:none;cursor:pointer;font:700 .97rem var(--ma-display);color:var(--ma-night)}
.ma-lex-tile summary::-webkit-details-marker{display:none}
.ma-lex-tile ul{list-style:none!important;margin:12px 0 0!important;padding:0!important}
.ma-lex-tile li a{display:flex;justify-content:space-between;padding:7px 0;border-top:1px solid var(--ma-hair);color:var(--ma-ink)!important}
.ma-lex-tile.ma-short li:nth-child(n+5){display:none}
@media (max-width:600px){.ma-lex-feature .ma-lex-grid{grid-template-columns:1fr;gap:10px}.ma-lex-az{overflow-x:auto;justify-content:flex-start;scrollbar-width:none}.ma-lex-az a{flex:0 0 36px;height:40px}.ma-lexpop{flex-wrap:nowrap;overflow-x:auto}}
```

**Barrierefreiheit:** Suchfeld mit sichtbarem Platzhalter + vorhandenem `label.screen-reader-text`; A–Z bleibt `<nav aria-label>`; Kacheln als native `<details>/<summary>` (Tastatur, Screenreader „erweitert/reduziert“); Icons `aria-hidden`. Kontraste: Weiß auf Night 15:1, #C9D8E6 auf Night ≈ 10:1, #9DB4C8 auf Night 6,9:1, Ink auf Weiß ≥ 14:1, Cobalt-Links auf Weiß 4,9:1. Tippflächen ≥ 38–44 px. Keine Animation. Keine Google-Fonts (Sora/Lato lokal).

**Nutzen:** Die meistbesuchte Seite wirkt sofort wie eine seriöse Gesundheitsbibliothek (Umfang sichtbar), Suchende landen schneller beim richtigen Begriff, die 203 Themenseiten werden gezielt angesteuert statt in einer Linkwand übersehen – mehr Seiten je Besuch, weniger Absprung (7 Tage: 84 %). Seitenlänge sinkt in der Nachbildung von ≈ 6.200 auf ≈ 2.000 px (Desktop) bzw. ≈ 6.400 auf ≈ 2.200 px (Handy). Neue Brücken zu Werte-Seiten und Quiz.

**Prüfung nach Umsetzung:** /medizin-lexikon/ und /en/medical-encyclopedia/ (Suche „Thrombose“, Fachgebiet-Filter, A–Z-Sprung), Handy 400 px, Tastatur, ohne JavaScript (alle Links sichtbar), anschließender Tiefen-Lauf fügt weiter vor `<!--MA-FEAT-..-->` ein; wp_verify_rendered_page + Cache leeren; Undo-Token notieren. Vergleichsbilder: Chat 23.11.2026 (vergleich_lexikon_desktop_2026-11-23.png, vergleich_lexikon_handy_2026-11-23.png; schematische Nachbildung mit Systemschrift).

---

## Entwurf 26.11.2026 – Laborwerte-Hub „Blutwerte verstehen: Laborwerte-Tabelle A–Z“ DE/EN (Wachstum)

**Ausgangslage (26.11.2026, Daten bis 25.11.):** Echte Besucher kommen zunehmend über Werte- und Laborseiten: /lpa-wert-lipoprotein-a/ ist mit 18 Sitzungen (7 Tage) die drittstärkste Seite nach Startseite und Lexikon-Portal. In der Search Console stammen die sichtbarsten Begriffe ebenfalls aus Laborwerten: „iron deficiency“ (54 Impr., Pos. 8,9), „how dangerous is high ldl cholesterol?“ (17 Impr., Pos. 6,9), „albumin“ (17 Impr.), Ferritin, HbA1c, eGFR, Leberwerte (alp and ggt), „228 ldl“. Inzwischen gibt es über ein Dutzend ausgebaute Laborwert-Seiten (Lp(a), LDL 6969/6975, Cholesterin 7071/7074, Triglyzeride 16702/16710, HbA1c-Umrechner 10858/10879, Ferritin 6934/6940, Eisenmangel 15410/15412, Albumin 10949/10955, Leberwerte 7054/7059, eGFR 6982/6989, PTT 16976/16984, Insulin/Korrekturfaktor) – aber **keine Übersichtsseite**, die sie bündelt (wp_search „Laborwerte“, status any: kein Hub; /gesundheitsfragen/ 17512 listet nur Einzelfragen, /gesundheitsrechner/ 10849 nur Rechner). Google erkennt Themen-Autorität vor allem über solche Hub-and-Spoke-Strukturen; Besucher, die mit einem Wert kommen, haben fast immer weitere Werte auf demselben Befund.

**Vorschlag:** Je eine neue Seite
- **DE:** „Blutwerte verstehen: Laborwerte-Tabelle von A bis Z“ – /laborwerte/ (Top-Level, Fokus „Laborwerte Tabelle“, „Blutwerte verstehen“)
- **EN:** „Blood Test Results Explained: Normal Ranges A–Z“ – /en/blood-test-results/ (Fokus „blood test results explained“, „normal blood test ranges“)

**Inhalt (BAUSTEINE.md Abschnitt 0):**
1. **Kurz gesagt (40–60 Wörter):** Was ein Referenzbereich ist, warum jedes Labor eigene Bereiche hat, warum ein einzelner Wert keine Diagnose ist.
2. **„So lesen Sie Ihren Befund“:** Spalten Wert · Einheit · Referenzbereich · Markierung H/L; Einheiten-Umrechnung mg/dl ↔ mmol/l (Formeln wie in den Einzelseiten bereits geprüft).
3. **Tabelle nach Organ gruppiert** (echte `<table>` mit `<th scope>`): Blutfette (LDL, HDL, Gesamtcholesterin, Triglyzeride, Lp(a)) · Zucker (HbA1c, Nüchternzucker) · Eisen (Ferritin, Hb) · Leber (GPT, GOT, Gamma-GT, AP, Albumin) · Niere (Kreatinin, eGFR, Harnstoff) · Gerinnung (PTT) – je Zeile 1 Satz „misst …“, typischer Erwachsenen-Bereich NUR wo in der verlinkten Einzelseite bereits mit Quelle belegt, sonst „siehe Einzelseite“, und Link „Ausführlich →“.
4. **„Häufig gesucht“-Zeile** mit den konkreten Werte-Seiten (LDL 228, Ferritin 45, HbA1c 54 mmol/mol, Blutdruck-Tabelle, Körpertemperatur).
5. **Wann ärztlich besprechen? (ma-warn):** stark auffällige Werte, Werte mit Beschwerden, Befund ohne Erläuterung – keine Selbstbehandlung.
6. **FAQ (ma-faq, 4):** „Was bedeuten H und L im Laborbefund?“, „Warum hat jedes Labor andere Normalwerte?“, „Muss man für eine Blutabnahme nüchtern sein?“, „Ist ein leicht erhöhter Wert gefährlich?“
7. **Rücklinks:** auf jeder Laborwert-Seite (DE + EN) eine Zeile `<p class="ma-hub-link"><strong>Alle Blutwerte im Überblick:</strong> <a href="/laborwerte/">Laborwerte-Tabelle A–Z</a></p>` vor „Quellen“ (wp_replace_in_page, expected_count 1); dazu Link im Lexikon-Portal-Kasten „Werte nachschlagen“ und auf /gesundheitsfragen/.
8. **Quellen:** nur bereits in den Einzelseiten geprüfte (ESC/EAS 2019 DOI, KDIGO 2024, WHO Ferritin 2020, MedlinePlus Albumin, NHS SPS Leberwerte) + allgemein MedlinePlus „How to understand your lab results“ (vor Verwendung per WebSearch prüfen).

**Was Claude nach Freigabe übernimmt (ca. 1 Lauf):** Bestandsliste aller Laborwert-Seiten per wp_search (DE/EN, status any), Werte nur aus den Einzelseiten übernehmen und gegen deren Quellen prüfen, Seiten anlegen (Entwurf → Rank Math → ma_lang/ma_translation_of → veröffentlichen), 20–24 Rücklinks setzen, wp_verify_rendered_page, Eintrag in SEO-BESTAND-PROTOKOLL.md, Wirkungskontrolle nach 14 Tagen im Tagesbericht. Künftige Laborwert-Seiten (Begriffsseiten-Lauf, Antwort-Seiten-Lauf) werden in den Hub eingetragen (Marker `<!--MA-LAB-ADD-->`).

**Was Dr. Atalay selbst tun müsste:** nur „Vorschlag freigeben“ schreiben; optional nach Veröffentlichung 5 Minuten fachlicher Blick auf die Bereichsspalte.

**Erwarteter Effekt (Schätzung, keine Garantie):** (1) Mehr Seiten je Besuch: Wer über Lp(a), LDL oder Ferritin kommt, findet die übrigen Werte seines Befunds mit einem Klick (Absprung derzeit ≈ 82 %). (2) Google: Bündelung von > 12 Werte-Seiten über eine stark verlinkte Hub-Seite stärkt die Themen-Autorität „Laborwerte“ und hilft den Einzelseiten, von Position 6–30 auf Seite 1 zu rücken; die Hub-Seite selbst kann für „Laborwerte Tabelle“/„Blutwerte verstehen“ (großes, ganzjähriges Suchfeld) ranken. Messbar nach 2–4 Wochen (Impressionen der Werte-Begriffe, interne Klicks). (3) AdSense-Reife: eigenständige, nützliche Nachschlage-Seite mit klarer Struktur – genau der Typ Inhalt, der gegen „Inhalte mit geringem Wert“ spricht; Anzeigenplätze später nur gekennzeichnet als „Anzeige“.

**Regeln/Risiken:** Keine individuelle Diagnose, keine Therapie- oder Dosierungsempfehlung, Hinweis „Labore haben eigene Referenzbereiche“ und „Allgemeine Information, ersetzt keine ärztliche Beratung.“; keine Zahl ohne Quelle; HWG (keine Präparate, keine Heilversprechen); Tabelle barrierefrei, Farbe nie einziges Merkmal; keine Google-Fonts, kein JavaScript nötig, kein Geld.

---

## Entwurf 30.11.2026 – Werte-Seiten: Antwortkarte mit Einordnungs-Skala (Design)

**Warum jetzt:** Echte Besucher kommen zunehmend über Werte-Seiten: /lpa-wert-lipoprotein-a/ ist mit 36 Sitzungen (7 Tage bis 29.11.) die zweitstärkste Seite nach der Startseite; in der Search Console bestehen beide Ausschnitte fast nur noch aus Zahlen-Suchen (Blutdruck 100/xx, Puls 100, Blutzucker 110, LDL, CRP). Der Lauf „Antwort-Seiten“ legt täglich neue Werte-Seiten an (u. a. Cholesterin 220, LDL 140, CRP 10, Blutdruck 100/60, Puls 100, Blutzucker nüchtern 110, HbA1c 6,0). Wer einen Wert eintippt, will in 3 Sekunden wissen: „Wo liegt mein Wert?“ – genau das zeigt die Seite heute nicht auf einen Blick. Gleichzeitig gilt: Google-KI-Übersichten nehmen reinen Textantworten Klicks weg; ein eigenes, visuelles Werkzeug ist ein Grund, die Seite zu öffnen und zu bleiben.

**Ist-Stand (gelesen 30.11.2026, Seite 18890 /cholesterin-220/, ein wp:html-Block):** „Kurz gesagt“ als normaler Absatz (5 Zeilen Fließtext), Einordnung „grenzwertig hoch“ steckt mitten im Satz; zwei Standard-Tabellen (figure.wp-block-table) ohne Hervorhebung des gesuchten Bereichs; auf dem Handy werden 3-spaltige Tabellen abgeschnitten bzw. seitlich gescrollt; Umrechnung mg/dl ↔ mmol/l nur im Fließtext; „Mehr zum Thema“ als einfache Linkliste. Kein visuelles Element oberhalb der ersten Bildschirmhöhe.

**Vorschlag:**
1. **Antwortkarte „Ihr Wert eingeordnet“** direkt unter dem Titel (Night-Verlauf wie Quiz-Ergebnis/Lexikon-Kopf): großer Wert (44 px) + Einheit + Umrechnung, **Kategorie-Plakette** (Text + Farbpunkt, z. B. „grenzwertig hoch“), darunter die **Einordnungs-Skala**: farbiger Balken mit Bereichsgrenzen (200 / 240), weiße Markierung mit Wert-Etikett, Beschriftung der Bereiche als Text unter dem Balken. Danach der bisherige „Kurz gesagt“-Satz (gekürzt) und die Leitlinien-Nennung („Einordnung nach NCEP ATP III (2001)“). Chips mit Kurzfakten (Umrechnung, nüchtern?, „Labore haben eigene Referenzbereiche“).
2. **Bereichstabellen** (Klasse mt): ruhige Kopfzeile in Mist/Versalien, Zeilenlinien in Hair, Kategorie mit Farbpunkt + Text, **Zeile des gesuchten Werts hervorgehoben „← Ihr Wert“**. Handy ≤ 600 px: jede Zeile als Karte mit Beschriftung (kein Abschneiden, kein seitliches Scrollen).
3. **„Andere Werte nachschlagen“** als Chips (Nachbarwerte derselben Messgröße + Laborwerte-Hub, sobald angelegt) statt Linkliste – mehr Seiten je Besuch.
4. Gilt für alle Werte-/Antwort-Seiten (DE + EN; EN-Beschriftung „Your value in context“, „← your value“, „Look up other values“) und auf Wunsch für Blutdruck-Tabelle 14952/14953 und Lp(a)-Seite.

**Technik (nach Freigabe):**
- CSS-Abschnitt „ma-value“ im Zusatz-CSS 2465 (Kern siehe unten, vollständige Nachbildung lokal: scratchpad/ws/after.html).
- Markup: Der Lauf „Antwort-Seiten“ erzeugt künftig die Karte (section.mv) statt des „Kurz gesagt“-Absatzes und setzt class="mt" + Zeile class="cur" in den Tabellen; Grenzwerte/Skala werden pro Seite aus den belegten Tabellenwerten berechnet (Position = (Wert − Skalenanfang) / Skalenbreite). Bestehende ca. 20 Werte-Seiten: einmaliger Nachrüst-Lauf per wp_replace_in_page (expected_count 1) – „Kurz gesagt“-Absatz bleibt inhaltlich erhalten, nur umschlossen. Kein JavaScript nötig.
- Prüfung: /cholesterin-220/, /ldl-140/, /blutdruck-100-60/, /en/cholesterol-220/, Handy 400 px, Tastatur, Screenreader-Text der Skala; wp_verify_rendered_page + Cache leeren; Undo über Customizer-Revision.

```css
/* ===== Werte-Seiten (Vorschlag 30.11.2026) ===== */
.mv{border-radius:18px;background:radial-gradient(120% 150% at 0% 0%,#123E63 0,var(--ma-night) 60%);color:#E6EEF6;padding:24px 26px 20px;margin:0 0 26px}
.mv-k{font:700 .7rem var(--ma-display);letter-spacing:.16em;text-transform:uppercase;color:var(--ma-baby)}
.mv-val{font:700 2.75rem/1 var(--ma-display);color:#fff}.mv-val small{font-size:1rem;font-weight:400;color:#C9D8E6;margin-left:6px}
.mv-badge{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;background:#FDF1E2;color:#8A4B0B;font-weight:700}
.mv-scale{position:relative;margin:30px 0 6px}
.mv-bar{display:flex;height:14px;border-radius:8px;overflow:hidden}
.mv-bar .s1{background:#5BC18F}.mv-bar .s2{background:#E8A33A}.mv-bar .s3{background:#E5675B}
.mv-pin{position:absolute;top:18px;height:22px;border-left:3px solid #fff}
.mv-pin::after{content:attr(data-v);position:absolute;top:-22px;left:-17px;background:#fff;color:var(--ma-night);font-weight:700;font-size:.75rem;padding:1px 6px;border-radius:6px}
.mv-leg{display:flex;font-size:.78rem;font-weight:700;margin-top:8px}
.mv-src{display:block;font-size:.78rem;color:#9DB4C8;margin-top:10px}
.mt{width:100%;border-collapse:separate;border-spacing:0;border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px var(--ma-hair)}
.mt th{background:var(--ma-mist);color:#0F4C7E;font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;text-align:left;padding:11px 14px}
.mt td{padding:11px 14px;border-top:1px solid var(--ma-hair)}
.mt tr.cur td{background:#FFF8EE}.mt tr.cur td:last-child::after{content:"← Ihr Wert";margin-left:8px;font-weight:700;color:#8A4B0B}
:lang(en) .mt tr.cur td:last-child::after{content:"← your value"}
.mv-next{display:flex;flex-wrap:wrap;gap:8px}.mv-next a{padding:7px 14px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px #C6DBEB;color:var(--ma-ink)!important}
@media (max-width:600px){.mv{padding:18px 16px}.mv-val{font-size:2.25rem}.mv-leg{font-size:.66rem}.mv-leg span{white-space:nowrap}
 .mt thead{display:none}.mt,.mt tbody,.mt tr,.mt td{display:block;width:100%}.mt tr{padding:10px 14px;border-top:1px solid var(--ma-hair)}.mt td{border:0;padding:2px 0}
 .mt td[data-l]::before{content:attr(data-l) ": ";color:var(--ma-slate);font-size:.8rem}}
```

**Barrierefreiheit:** Skala als `role="img"` mit vollständigem `aria-label` in Worten („Skala Gesamtcholesterin: unter 200 wünschenswert, 200 bis 239 grenzwertig hoch, ab 240 hoch. 220 liegt im Bereich grenzwertig hoch.“); Farbe nie einziges Merkmal (Plakette und Tabellenzeile tragen Text, „← Ihr Wert“); Karte `<section aria-labelledby>`; Tabellen bleiben echte `<table>` mit `<th>`; Handy-Karten mit Beschriftung per `data-l`. Kontraste: Weiß auf Night 15:1, #C9D8E6 auf Night ≈ 10:1, #9DB4C8 auf Night 6,9:1, Plakette #8A4B0B auf #FDF1E2 ≈ 7:1, Legende #9FE3C0/#F6C98A/#F7B2AA auf Night ≥ 8:1, Ink auf Weiß ≥ 14:1. Keine Animation, keine Google-Fonts (Sora/Lato lokal), kein JavaScript.

**HWG/Inhalt:** Karte zeigt nur die bereits belegte Einordnung der Seite (mit Leitlinienname und Jahr), keine individuelle Diagnose; Hinweis „Labore haben eigene Referenzbereiche“ sichtbar; Warnzeichen-Kasten und Hinweis „Allgemeine Information …“ bleiben unverändert.

**Nutzen:** Die Antwort auf die Suchfrage steht in der ersten Bildschirmhöhe als Bild + Text – schneller erfasst als jeder Fließtext, ein Grund, die Seite trotz KI-Übersicht zu öffnen und zu teilen. Tabellen werden auf dem Handy erstmals vollständig lesbar (Großteil der Wertesuchen kommt mobil), „Andere Werte nachschlagen“ erhöht die Seiten je Besuch (Absprung 7 Tage 78 %). Einheitliches, wiedererkennbares Werkzeug-Design für die wachsende Werte-Bibliothek – positiv für Nutzersignale und AdSense-Eindruck („eigenständiger Nutzwert“). Vergleichsbilder: Chat 30.11.2026 (vergleich_werteseiten_desk_2026-11-30.png, vergleich_werteseiten_mob_2026-11-30.png; Nachbildung mit Systemschrift).

---

## Entwurf 03.12.2026 – Blutdruck-„100er-Reihe“: Antwort-Seite 100/60 zur Wertetabelle 100/50–100/70 ausbauen (Wachstum)

**Ausgangslage (03.12.2026, Search Console über MonsterInsights, 05.11.–02.12.):** 120 Impressionen, 7 Klicks, Ø-Position 44,7 (Vorperiode 66 / 1 / 58,8). Im sichtbaren Ausschnitt bildet sich ein klarer **Suchcluster um systolisch 100**: „100 - 52“ (Pos. 9,5), „100 - 54“ (5 Impr., Pos. 12,7), „100 63“ (20,5), „100 60“ (5 Impr., 47,9), „100 62“ (7 Impr., 51,6), „100 57“ (55,5), „100 60 bp“ (53,3), „100 60 blood pressure is it normal“ (69,5), „100 60 blood pressure female“ (85,5) / „male“ (80), „100 64 blood pressure“ (78), „100 50 bp“ (85), „100 53 blood pressure“ (81), „100 60 pressione“ (10) – rund 20 Varianten, überwiegend englisch, fast alle auf Seite 3–9. Google ordnet sie den bestehenden Antwort-Seiten **„Blutdruck 100/60 – ist das normal?“ (DE 17475, /blutdruck-100-60/)** und **„Blood pressure 100/60 – is that normal?“ (EN 17491, /en/blood-pressure-100-60/)** zu; diese beantworten aber nur genau 100/60. Wer „100/54“ oder „100/62 female“ sucht, findet seinen Wert nicht – deshalb die schwachen Positionen. Echte Besucher (geschätzt, nach ÷2) ≈ 170 Sitzungen in 7 Tagen, Google liefert davon bisher nur Einzelklicks.

**Vorschlag (Ausbau, keine neue Seite – vermeidet Doppelungen):**
1. **Wertetabelle „100 zu 50 bis 70“** direkt unter „Kurz gesagt“: Zeilen 100/50, 100/52, 100/54, 100/56, 100/58, 100/60, 100/62, 100/64, 100/66, 100/68, 100/70 – je Zeile Pulsdruck (Differenz, gerechnet), Einordnung in Worten nach ESC-Leitlinie 2024 (alle „nicht erhöht“; Hinweis ab wann der untere Wert als niedrig gilt nur, wo in der Seite bereits belegt), jede Zeile mit Sprungmarke (id="bp-100-54" usw.), damit Google gezielt auf den Wert verlinken kann. Echte `<table>` mit `<th scope>`.
2. **Abschnitt „Bei Frauen und Männern“ / „In women and men“:** gleiche Grenzwerte für beide Geschlechter (Leitlinie unterscheidet nicht), typische Gründe für eher niedrige Werte (schlanke junge Frauen, Schwangerschaft, Ausdauersport) – nur belegte Aussagen.
3. **FAQ ergänzen (ma-faq, +3):** „Ist 100/54 zu niedrig?“, „Ist 100/62 ein guter Blutdruck?“, „Ist 100/60 bei Frauen normal?“ (EN entsprechend, inkl. „100 over 60“).
4. **Rank Math:** EN-Titel „100/60 Blood Pressure: Is It Normal? Chart 100/50–100/70“, Beschreibung mit „female/male“ und „100/54, 100/62“; DE-Titel „Blutdruck 100/60 und 100 zu 50–70: normal? Tabelle“. Slug bleibt.
5. **Interne Links:** von Blutdruck-Tabelle 14952/14953, Blutdruck-Rechner 17064/17068 und Hypotonie-Seite 14387/14391 je ein Satz-Link „Werte mit oberem Wert 100“ auf die Tabelle (wp_replace_in_page, expected_count 1). Optional italienische Suche „pressione“ ignorieren (keine IT-Fassung).

**Was Claude nach Freigabe übernimmt (ca. ½ Lauf, kann im nächsten SEO-Bestand-Lauf mitlaufen):** Tabelle per Python rechnen, Einordnungen nur aus den in 17475/17491 bereits zitierten Quellen (ESC 2024) übernehmen, Ergänzungen per wp_replace_in_page einfügen, Rank-Math-Meta setzen, wp_verify_rendered_page, Eintrag in SEO-BESTAND-PROTOKOLL.md, Wirkungskontrolle nach 14 Tagen im Tagesbericht (Positionen der 100/xx-Varianten).

**Was Dr. Atalay selbst tun müsste:** nur „Vorschlag freigeben“ schreiben.

**Erwarteter Effekt (Schätzung, keine Garantie):** Ein Seitenpaar deckt danach rund 20 Suchvarianten ab statt einer. Bei Wertesuchen sind Seiten mit exaktem Wert in Tabelle/Überschrift typischerweise deutlich besser platziert; Ziel: die Varianten von Platz 50–85 auf Platz < 20, „100 - 52/54“ auf Seite 1. Messbar nach 2–3 Wochen. Das Muster (Reihe statt Einzelwert) lässt sich danach auf weitere Cluster übertragen (z. B. 110/xx, 120/xx), sobald sie in der Search Console auftauchen. AdSense: Nachschlage-Tabellen mit Eigenwert stärken den Eindruck „nützlicher, eigenständiger Inhalt“; Anzeigen später nur gekennzeichnet als „Anzeige“.

**Regeln/Risiken:** Keine individuelle Diagnose; Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung.“ bleibt; Warnzeichen-Kasten (Schwindel/Ohnmacht → ärztlich abklären) bleibt unverändert; keine Präparate (HWG); keine unsicheren Grenzwerte; nichts kopieren; Farbe nie einziges Merkmal; kein JavaScript, keine Google-Fonts, kein Geld.

---

## Entwurf 07.12.2026 – Info-Bausteine „Wann zum Arzt?“ und „Häufige Fragen“ (Design)

**Warum jetzt:** Beide Bausteine stehen inzwischen auf mehreren Hundert Seiten – jede Lexikon-Begriffsseite (2×/Tag 8 DE + 8 EN), jede Antwort-Seite (täglich 4 Paare), jeder Mythos-Check und jeder neue Beitrag (BAUSTEINE.md Abschnitt 0). Unter den meistbesuchten Seiten der letzten 7 Tage (30.11.–06.12.) sind mehrere solche Seiten: /medizin-lexikon/o/osteopenie/ (16), /medizin-lexikon/a/anteroseptaler-infarkt/ (12), /medizin-lexikon/h/hodentorsion/ (6), /mythos-check-kaugummi-verschluckt/ (12). Eine einzige CSS-Änderung verbessert also auf einen Schlag die wichtigsten Inhaltsseiten – ohne Eingriff in die Inhalte.

**Ist-Stand (gelesen 07.12.2026, Header 2386, Stilblock „ma-blocks-css“):**
- „Wann zum Arzt?“: ganzer Kasten in Hellrosa (#FBEBEC) mit rotem Rand links; Überschrift 0,78rem in Versalien (wirkt wie ein Etikett, nicht wie eine Überschrift); der wichtigste Satz (Notfall → 112) ist ein langer, fett-roter Absatz ohne Gliederung (auf dem Handy 9 Zeilen Fettdruck); die Nummern 112 und 116 117 sind Text – auf dem Handy nicht antippbar. Rot auf der ganzen Fläche bei jeder Seite → „Alarm-Müdigkeit“, die echte Notfall-Zeile hebt sich nicht ab.
- „Häufige Fragen“: Kopf ebenfalls 0,78rem-Versalien in Slate; Fragen mit 10 px Abstand (Tippfläche knapp, < 44 px), Auf/Zu nur als kleines „+“/„–“; keine Angabe, wie viele Fragen folgen; kein „Alle aufklappen“ (Leser, die alles lesen wollen, müssen jede Frage einzeln öffnen).

**Vorschlag:**
1. **Warnkasten ruhig, Notfall deutlich:** weiße Karte mit zartem Rot-Ring, Kopf „Wann zum Arzt?“ in normaler Schreibweise (1,12rem) mit Warn-Symbol-Kachel; Warnzeichen als Liste mit roten Ring-Markern (16-px-Text statt 15 px). Darunter der **Notfall-Streifen** (voll rot, weiße Schrift) mit großer **„112“-Plakette**; im Text werden „112“ und „116 117“ automatisch zu **anklickbaren Telefon-Links** (tel:112, tel:116117; 116 117 als helle Kapsel). Rot nur dort, wo es um den Notfall geht.
2. **FAQ als echtes Akkordeon:** Kopf mit „?“-Kachel (Lexikon-Verlauf), Titel 1,12rem, Zähler „4 Fragen“ und Knopf **„Alle aufklappen“** (EN „Expand all“); Fragen als 56-px-Zeilen mit Chevron im Mist-Kreis, geöffnete Frage mit Cobalt-Linie links und leichtem Hintergrund, Antwort 16 px, max. 68 Zeichen Zeilenlänge.
3. **Handy:** beide Kästen randlos (volle Breite), Zähler ausgeblendet, Knopf kompakt.
4. Gilt automatisch für DE und EN (Texte des Skripts zweisprachig), keine Änderung an Seiteninhalten.

**Technik (nach Freigabe):** CSS-Abschnitt ersetzt die Regeln für .ma-warn/.ma-faq in „ma-blocks-css“ (Header 2386; Studien-Ampel und Mythos-Urteil bleiben unverändert); kleines Skript `ma-blocks-js` im Header (nach `ma-head-js`): verpackt den Text von .ma-warn-112 in ein span, setzt tel:-Links um 112/116 117 (nur Textknoten, kein innerHTML), ergänzt Fragenzahl + „Alle aufklappen“ (button mit aria-expanded). Ohne JavaScript: Kasten und FAQ sehen trotzdem neu aus, nur ohne Telefon-Links und Knopf. Nachbildung lokal: scratchpad/bs/vorher.html, nachher.html.
```css
/* ===== Info-Bausteine: Wann zum Arzt? + Häufige Fragen (Vorschlag 07.12.2026) ===== */
.ma-warn,.ma-faq{--no:#B4232A;--no-ink:#8E1B21;margin:2.4rem 0;border-radius:16px;font-size:1rem;line-height:1.6}
/* Wann zum Arzt? */
.ma-warn{background:#fff;box-shadow:0 0 0 1px #F1D3D5,0 14px 30px -26px rgba(180,35,42,.55);padding:0;overflow:hidden}
.ma-warn .ma-warn-h{display:flex;align-items:center;gap:12px;margin:0!important;padding:16px 22px 12px!important;font:700 1.12rem var(--ma-display)!important;letter-spacing:0!important;text-transform:none!important;color:var(--ma-ink)!important}
.ma-warn .ma-warn-h::before{content:"";flex:0 0 36px;height:36px;border-radius:10px;background:#FBEBEC url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23B4232A' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3 2.5 20h19z'/%3E%3Cpath d='M12 10v4.5M12 17.6v.1'/%3E%3C/svg%3E") center/20px no-repeat}
.ma-warn ul{list-style:none!important;margin:0!important;padding:2px 22px 14px!important;display:grid;gap:8px}
.ma-warn li{position:relative;margin:0!important;padding-left:28px!important;color:#2A1A1C;font-size:1rem!important;line-height:1.55!important}
.ma-warn li::before{content:"";position:absolute;left:4px;top:.42em;width:12px;height:12px;border-radius:50%;box-shadow:inset 0 0 0 3px var(--no)}
.ma-warn-112{display:flex;gap:14px;align-items:center;margin:0!important;padding:14px 22px!important;background:var(--no);color:#fff!important;font-weight:400;font-size:.97rem!important;line-height:1.5}
.ma-warn-112::before{content:"112";flex:0 0 auto;display:grid;place-items:center;min-width:64px;height:48px;border-radius:12px;background:#fff;color:var(--no);font:800 1.45rem var(--ma-display);letter-spacing:.02em}
.ma-warn-112 a{color:#fff!important;font-weight:700;text-decoration:underline;text-underline-offset:3px}
.ma-warn-112 .ma-tel-kv{display:inline-block;margin-top:2px;padding:2px 10px;border-radius:999px;background:rgba(255,255,255,.16);font-weight:700;color:#fff!important;text-decoration:none}
/* Häufige Fragen */
.ma-faq{background:#fff;box-shadow:0 0 0 1px var(--ma-hair),0 14px 30px -26px rgba(11,34,54,.45);padding:0;overflow:hidden}
.ma-faq .ma-faq-h{display:flex;align-items:center;gap:12px;margin:0!important;padding:16px 22px!important;border-bottom:1px solid var(--ma-hair)!important;font:700 1.12rem var(--ma-display)!important;letter-spacing:0!important;text-transform:none!important;color:var(--ma-ink)!important}
.ma-faq .ma-faq-h::before{content:"?";flex:0 0 36px;height:36px;border-radius:10px;display:grid;place-items:center;background:linear-gradient(135deg,#5FB4E8,var(--ma-cobalt) 60%,#0F4C7E);color:#fff;font-size:1.05rem}
.ma-faq-n{font:400 .84rem var(--ma-sans);color:var(--ma-slate)}
.ma-faq-all{margin-left:auto;border:0;background:var(--ma-mist);color:#0F4C7E;font:600 .8rem var(--ma-display);padding:8px 12px;border-radius:999px;cursor:pointer;min-height:36px}
.ma-faq details{border-top:1px solid var(--ma-hair);padding:0}
.ma-faq .ma-faq-h + details{border-top:0}
.ma-faq summary{cursor:pointer;list-style:none;display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:56px;padding:12px 22px;font:600 1.02rem/1.4 var(--ma-display);color:var(--ma-ink)}
.ma-faq summary::-webkit-details-marker{display:none}
.ma-faq summary::after{content:"";flex:0 0 30px;height:30px;border-radius:50%;background:var(--ma-mist) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231A74B8' stroke-width='2.6' stroke-linecap='round'%3E%3Cpath d='m7 10 5 5 5-5'/%3E%3C/svg%3E") center/18px no-repeat;transition:transform .2s}
.ma-faq summary:hover{background:#F7FBFE}
.ma-faq summary:focus-visible{outline:3px solid var(--ma-cobalt);outline-offset:-3px}
.ma-faq details[open]{background:linear-gradient(90deg,var(--ma-cobalt) 0 3px,#F7FBFE 3px)}
.ma-faq details[open] summary::after{transform:rotate(180deg)}
.ma-faq details p{margin:0!important;padding:0 22px 16px!important;color:#22394E;font-size:1rem!important;line-height:1.65!important;max-width:68ch}
@media (max-width:600px){
 .ma-warn,.ma-faq{margin:2rem -18px;border-radius:0}
 .ma-warn .ma-warn-h,.ma-faq .ma-faq-h{padding:14px 18px!important;font-size:1.04rem!important}
 .ma-warn ul{padding:2px 18px 14px!important}
 .ma-warn-112{padding:14px 18px!important}
 .ma-faq summary{padding:12px 18px;font-size:.98rem}
 .ma-faq details p{padding:0 18px 14px!important}
 .ma-faq-all{font-size:.74rem;padding:6px 10px}
 .ma-faq-n{display:none}
}
@media (prefers-reduced-motion:reduce){.ma-faq summary::after{transition:none}}
```
```js
(function(){
 var en=document.documentElement.lang.indexOf('en')===0;
 document.querySelectorAll('.ma-warn-112').forEach(function(p){
  var sp=document.createElement('span');while(p.firstChild)sp.appendChild(p.firstChild);p.appendChild(sp);
  var w=document.createTreeWalker(p,NodeFilter.SHOW_TEXT),n,list=[];while(n=w.nextNode())list.push(n);
  list.forEach(function(t){var m=t.data.match(/(112|116 117)/);if(!m||t.parentNode.closest('a'))return;
   var parts=t.data.split(/(112|116 117)/),f=document.createDocumentFragment();
   parts.forEach(function(s){if(s==='112'||s==='116 117'){var a=document.createElement('a');a.href='tel:'+s.replace(/ /g,'');a.textContent=s;if(s!=='112')a.className='ma-tel-kv';f.appendChild(a);}else if(s)f.appendChild(document.createTextNode(s));});
   t.parentNode.replaceChild(f,t);});
 });
 document.querySelectorAll('.ma-faq').forEach(function(s){
  var h=s.querySelector('.ma-faq-h'),d=s.querySelectorAll('details');if(!h||d.length<2)return;
  var c=document.createElement('span');c.className='ma-faq-n';c.textContent=d.length+(en?' questions':' Fragen');h.appendChild(c);
  var b=document.createElement('button');b.type='button';b.className='ma-faq-all';b.textContent=en?'Expand all':'Alle aufklappen';b.setAttribute('aria-expanded','false');
  b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')!=='true';d.forEach(function(x){x.open=o});b.setAttribute('aria-expanded',o);b.textContent=o?(en?'Collapse all':'Alle zuklappen'):(en?'Expand all':'Alle aufklappen');});
  h.appendChild(b);
 });
})();
```

**Barrierefreiheit:** Überschriften bleiben p-Elemente wie bisher (keine h3 in Bausteinen); FAQ weiter native details/summary (Tastatur, Screenreader „erweitert/reduziert“), Fokusring 3 px Cobalt innen; Knopf mit aria-expanded; Symbole rein dekorativ (CSS-Hintergrund). Kontraste: Weiß auf #B4232A 6,3:1; #B4232A auf Weiß 6,3:1; #2A1A1C auf Weiß ≈ 16:1; Ink auf Weiß 15:1; #0F4C7E auf #EAF5FD 7,6:1; Slate 5,9:1. Tippflächen Fragen ≥ 56 px, Knopf ≥ 36 px. Bei prefers-reduced-motion keine Drehanimation. Keine Google-Fonts (Sora/Lato lokal).

**HWG/Inhalt:** keine inhaltliche Änderung; Notfallhinweis wird sichtbarer und direkt wählbar (Sicherheitsgewinn). Keine Werbung.

**Nutzen:** Der wichtigste Sicherheitshinweis jeder Krankheitsseite ist auf einen Blick erkennbar und auf dem Handy mit einem Tipp wählbar; die übrigen Warnzeichen wirken sachlich statt alarmierend. Die FAQ wird übersichtlicher und schneller lesbar (Fragenzahl, „Alle aufklappen“, größere Tippflächen) – mehr gelesene Antworten, längere Verweildauer, einheitlich hochwertiger Eindruck auf Hunderten Seiten (Qualitätssignal für Google und die AdSense-Neuprüfung).

**Prüfung nach Umsetzung:** /medizin-lexikon/o/osteopenie/, /medizin-lexikon/f/fieber/, eine Antwort-Seite (/ferritin-niedrig/), ein Mythos-Check, eine EN-Begriffsseite; Handy 400 px, Tastatur, ohne JavaScript; tel:-Links auf dem Handy; wp_verify_rendered_page + Cache leeren; Undo-Token notieren. Vergleichsbilder: Chat 07.12.2026 (vergleich_infobausteine_desk_2026-12-07.png, vergleich_infobausteine_mob_2026-12-07.png; Nachbildung mit Systemschrift).

---

## Entwurf 10.12.2026 – Lp(a)-Themencluster: Folgeseiten zur stärksten Inhaltsseite (Wachstum)

**Ausgangslage (10.12.2026, MonsterInsights 03.–09.12.):** Der Lp(a)-Beitrag (DE 15443 /lpa-wert-lipoprotein-a/, EN 15449 /en/lipoprotein-a-lpa-test/) ist die **stärkste Inhaltsseite der Website**: 57 Sitzungen in 7 Tagen (32 + 25 unter altem und neuem Titelstand), fast so viel wie die Startseite (60) und doppelt so viel wie das Lexikon-Portal (27). Der Trend ist stabil steigend (7 Tage bis 25.11.: 18, bis 29.11.: 36, bis 09.12.: 57). Wer dort landet, hat in aller Regel gerade einen Befund bekommen – und hat sofort Anschlussfragen: „Mein Wert ist erhöht – was jetzt?“, „Mein Labor schreibt nmol/l, die Seite mg/dl – ist das hoch?“, „Kann ich das mit Ernährung senken?“. Bestandsprüfung (wp_search „Lp(a)“, status any, 10.12.2026): Es gibt nur den Erklär-Beitrag DE/EN, den Wochenrückblick KW 46 (Studie Lp(a)HORIZON) und Erwähnungen auf den Antwort-Seiten LDL 100/140 und Cholesterin 220 – **keine einzige Seite für diese Anschlussfragen**. Die Besucher springen deshalb nach einer Seite ab (Absprung gesamt 7 Tage 68 %).

**Vorschlag (Themencluster, 5 neue Seiten, keine Doppelungen):**
1. **Antwort-Seite „Lp(a) erhöht – was tun? Sinnvolle Schritte nach dem Befund“** – DE /lpa-erhoeht/, EN „High Lp(a) – what now? Sensible steps after your result“ /en/high-lpa/. Aufbau wie die Antwort-Seiten (Typ B): „Kurz gesagt“ (Lp(a) ist überwiegend erblich und durch Lebensstil kaum veränderbar; entscheidend ist, die übrigen Risikofaktoren besonders konsequent zu behandeln: LDL, Blutdruck, Rauchen, Diabetes), Abschnitt „Was der Wert für das Herz-Kreislauf-Risiko bedeutet“, „Was Sie tun können“ (Risikofaktoren mit Ärztin/Arzt besprechen, Familie – Lp(a) bei Verwandten ersten Grades messen lassen, regelmäßige Kontrolle der übrigen Werte), „Wie ist der Stand der Forschung?“ (neutral: spezifische Lp(a)-Senker werden in großen Studien geprüft, eine erste große Studie hat ihr Hauptziel verfehlt – Link auf eigenen Wochenrückblick KW 46; keine Präparatenamen als Empfehlung, keine Dosierungen), ma-warn (Brustschmerz, Atemnot, Lähmung, Sprachstörung → 112), ma-faq (4: „Ist ein erhöhter Lp(a)-Wert gefährlich?“, „Muss ich Medikamente nehmen?“, „Sollte meine Familie sich testen lassen?“, „Muss man Lp(a) wiederholt messen?“).
2. **Antwort-Seite „Lp(a)-Werte-Tabelle: mg/dl oder nmol/l – ab wann ist der Wert hoch?“** – DE /lpa-werte-tabelle/, EN „Lp(a) levels chart: mg/dL or nmol/L – when is it high?“ /en/lpa-levels-chart/. Tabelle der Risikobereiche in beiden Einheiten – Grenzwerte NUR aus den in 15443/15449 bereits zitierten und geprüften Leitlinien (ESC/EAS 2019, EAS-Konsensus 2022), mit deutlichem Hinweis, dass sich mg/dl und nmol/l **nicht exakt umrechnen lassen** (Messverfahren/Isoformen) und Labore eigene Referenzbereiche haben; FAQ zu typischen Befundzahlen („Ist Lp(a) 75 nmol/l hoch?“, „Lp(a) 30 mg/dl normal?“, „Warum hat mein Labor eine andere Einheit?“). Format wie Werte-Seiten (Tabelle mit `<th scope>`; nach Freigabe des Vorschlags 30.11. mit Antwortkarte).
3. **Mythos-Check „Lässt sich Lp(a) durch Ernährung senken?“** (DE/EN) – als Themenvorschlag an den täglichen Mythos-Check-Lauf; Urteil nach Quellenlage, verlinkt auf 1. und 2.
4. **Verlinkung:** in 15443/15449 vor „Quellen“ zwei Zeilen `<p class="ma-hub-link"><strong>Auch interessant:</strong> …</p>` (expected_count 1); auf LDL 100/140 und Cholesterin 220 (DE/EN) Link auf die Lp(a)-Werte-Tabelle; Eintrag auf /gesundheitsfragen/ bzw. /en/health-questions/; im Laborwerte-Hub, falls der Vorschlag 26.11. freigegeben wird.
5. **Reichweite:** 1 Facebook-Link-Beitrag zur Lp(a)-Seite (eigene Seite, keine bezahlte Bewerbung) und Hinweis im nächsten Wochenrückblick; der vorhandene Lp(a)-Short (Vorlage beispiel_lpa) bekommt im ersten Kommentar den Link auf „Lp(a) erhöht – was tun?“.

**Was Claude nach Freigabe übernimmt (ca. 1 Lauf, alternativ im nächsten Antwort-Seiten-Lauf statt der freien Themen):** Doppelungsprüfung DE/EN, Recherche und Quellenprüfung (nur per WebSearch/WebFetch bestätigte Quellen, Leitlinien mit Jahr), Texte 650–850 Wörter je Seite, Seiten anlegen wie im Antwort-Seiten-Lauf (Entwurf → Rank Math → ma_lang/ma_translation_of → veröffentlichen), Hinweis-Links setzen, wp_verify_rendered_page, Protokoll in ANALYSE-WETTBEWERB-2026-11-21.md und SEO-BESTAND-PROTOKOLL.md, Wirkungskontrolle im Tagesbericht (Sitzungen der neuen Seiten, Weiterklicks von 15443).

**Was Dr. Atalay selbst tun müsste:** nur „Vorschlag freigeben“ schreiben. Optional (5 Min.): fachlicher Blick auf die Risikobereichs-Tabelle der Seite 2 nach Veröffentlichung.

**Erwarteter Effekt (Schätzung, keine Garantie):** (1) Sofort: Wenn nur jeder fünfte Lp(a)-Besucher einen der neuen Links nutzt, sind das ≈ 10–12 zusätzliche Seitenaufrufe pro Woche und spürbar weniger Absprünge auf der stärksten Seite. (2) Google: Ein Cluster aus Erklärseite + „was tun?“ + Werte-Tabelle stärkt die Themen-Autorität „Lp(a)“; Befund-Suchen mit Zahl und Einheit („lp(a) 75 nmol/l“, „lp(a) erhöht was tun“) sind ein wachsendes Suchfeld, weil die ESC/EAS-Empfehlung zur einmaligen Messung immer mehr Menschen einen Befund beschert. Erste Wirkung nach 2–4 Wochen messbar. (3) AdSense-Reife: ausführliche, eigenständige Nachschlage- und Orientierungsseiten statt dünner Inhalte; Anzeigen später nur gekennzeichnet als „Anzeige“.

**Regeln/Risiken:** Keine individuelle Diagnose, keine Therapie-/Dosierungsempfehlung, keine Präparate- oder Firmennamen als Empfehlung (HWG), keine Heilversprechen; Unsicherheit der Umrechnung offen benennen; nur belegte Grenzwerte; Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung.“; nichts kopieren; Tabellen barrierefrei, Farbe nie einziges Merkmal; kein JavaScript, keine Google-Fonts, kein Geld.

---

## Entwurf 14.12.2026 – „Auf einen Blick“ als Merkkarte + Vergleichstabellen ohne seitliches Wischen (Design)

**Warum jetzt:** Nach der zweiten AdSense-Ablehnung (12.12.2026, „Minderwertige Inhalte“) werden Inhalte im Akkord vertieft – jede neue und jede vertiefte Seite bekommt laut BAUSTEINE.md Abschnitt 0 den Kasten „Auf einen Blick“ (`.ma-kasten`), und der Lauf „Antwort-Seiten“ legt 2× täglich je 2 Vergleichsseiten „X oder Y?“ mit Vergleichstabelle an. Die beiden Bausteine stehen damit auf Hunderten Seiten, auch auf den meistbesuchten (7 Tage 07.–13.12.: Lp(a) 53, Fieber 36, Hyaluronsäure Knie 24, Denervierung nach Wilhelm 20 Sitzungen). Wie hochwertig eine Seite in den ersten Sekunden wirkt, entscheidet über Absprung (7 Tage 65 %) und über den Qualitätseindruck bei der nächsten AdSense-Prüfung. Die Bausteine ma-warn/ma-faq sind bereits vorgeschlagen (07.12.); „Auf einen Blick“ und Tabellen noch nicht.

**Ist-Stand (gelesen 14.12.2026, Zusatz-CSS 2465):**
- `.ma-kasten`: Mist-Fläche (#EAF5FD) mit Haarlinie und 4-px-Sky-Rand links, Überschrift 1,02rem, Liste als Standard-Aufzählung (disc) in 0,98rem ohne Abstand zwischen den Punkten – auf dem Handy wirken 4 Punkte wie ein Textblock; der Kasten hebt sich kaum vom Fließtext ab.
- Tabellen in Beiträgen/Seiten (`.wp-block-post-content table`): volles Gitter (alle Zellen mit Rahmen), Kopfzeile nur Mist, keine Hervorhebung der Merkmalsspalte; **auf dem Handy `display:block; overflow-x:auto`** – bei Vergleichstabellen (3 Spalten Merkmal | X | Y) ist die dritte Spalte abgeschnitten und muss seitlich gewischt werden, was die meisten Nutzer nicht tun. Gerade die Kernaussage (Unterschied X ↔ Y) ist damit mobil schlecht lesbar (Handy-Anteil der echten Besucher hoch).

**Vorschlag:**
1. **„Auf einen Blick“ als Merkkarte:** weiße Karte mit zartem Schatten, Kopfzeile in Mist mit Häkchen-Kachel (Lexikon-Verlauf #5FB4E8 → Cobalt → #0F4C7E) und Titel 1,05rem in Night; Punkte als luftige Liste mit Sky-Ring-Markern, Trennlinien in Hair, Text 16 px, Fettung bleibt. Handy: randlos (volle Breite).
2. **Vergleichstabellen ruhig und klar** (nur Tabellen in `figure.ma-cmp` bzw. per Skript erkannte Tabellen mit 3 Spalten und Kopfzeile „Merkmal“/„Feature“): Kopfzeile Night mit weißer Schrift, Merkmalsspalte als Versal-Kicker in Baby auf #123E63; Zellen ohne Gitter, nur Zeilenlinien, Zebra-Zeilen #F7FBFE, Merkmal in Sora 600 #0F4C7E, abgerundete Ecken, Bildunterschrift „Allgemeine Einordnung, ersetzt keine ärztliche Untersuchung.“
3. **Handy ≤ 600 px: Karten statt Wischen** – jede Zeile wird eine Karte: Merkmal als Kopf (Mist, Versalien), darunter „Arthrose …“ / „Arthritis …“ mit kleiner Cobalt-Beschriftung (aus der Kopfzeile, `data-l`). Nichts abgeschnitten, alles untereinander lesbar.
4. Andere Tabellen (Werte-Tabellen, Quellen, Rechner) bleiben unverändert bzw. folgen dem Vorschlag 30.11. (Klasse `mt`).

**Technik (nach Freigabe):**
- CSS-Abschnitt „ma-kasten-cmp“ im Zusatz-CSS 2465: ersetzt die bisherigen `.ma-kasten`-Regeln (Block „Info-Kästen in Beiträgen“, `.ma-weiterlesen`/`.ma-serie` bleiben unverändert) und ergänzt `.ma-cmp`.
- Kleines Skript `ma-cmp-js` im Header 2386 (nach `ma-head-js`): findet in `.wp-block-post-content` Tabellen mit `thead` und genau 3 Spalten, deren erste Kopfzelle „Merkmal“/„Feature“/„Kriterium“ lautet, setzt Klasse `ma-cmp` an die umgebende `figure` (bzw. umschließt die Tabelle) und schreibt je Zelle `data-l` = Spaltenüberschrift (per `setAttribute`, kein innerHTML). Ohne JavaScript: Tabelle sieht aus wie heute – kein Ausfall. Der Lauf „Antwort-Seiten“ setzt künftig direkt `<figure class="ma-cmp">` und `data-l`.
- Kern-CSS (Nachbildung lokal: /home/claude/dv/nachher.html):
```css
/* ===== Auf einen Blick + Vergleichstabellen (Vorschlag 14.12.2026) ===== */
.wp-block-post-content .ma-kasten{position:relative;margin:2rem 0!important;padding:0!important;border:0!important;border-radius:16px;background:#fff!important;box-shadow:0 0 0 1px var(--ma-hair),0 14px 30px -26px rgba(11,34,54,.45);overflow:hidden}
.wp-block-post-content .ma-kasten h3{display:flex!important;align-items:center;gap:12px;margin:0!important;padding:14px 22px!important;background:var(--ma-mist);font:700 1.05rem var(--ma-display)!important;color:var(--ma-night)!important}
.wp-block-post-content .ma-kasten h3::before{content:"";flex:0 0 30px;height:30px;border-radius:9px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.2 4.2L19 7'/%3E%3C/svg%3E") center/17px no-repeat,linear-gradient(135deg,#5FB4E8,#1A74B8 60%,#0F4C7E)}
.wp-block-post-content .ma-kasten ul{list-style:none!important;margin:0!important;padding:10px 22px 16px!important;display:grid;gap:2px}
.wp-block-post-content .ma-kasten ul li{position:relative;padding:8px 0 8px 26px!important;font-size:1rem;line-height:1.55;color:#22394E;border-top:1px solid var(--ma-hair)}
.wp-block-post-content .ma-kasten ul li:first-child{border-top:0}
.wp-block-post-content .ma-kasten ul li::before{content:""!important;display:block!important;position:absolute;left:2px;top:.95em;width:10px;height:10px;border-radius:50%;box-shadow:inset 0 0 0 3px var(--ma-sky)}
.ma-cmp{margin:1.8rem 0}
.ma-cmp table{width:100%;border-collapse:separate!important;border-spacing:0;border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px var(--ma-hair);font-size:.95rem;display:table!important}
.ma-cmp th,.ma-cmp td{border:0!important}
.ma-cmp thead th{background:var(--ma-night)!important;color:#fff;font:700 .95rem var(--ma-display);padding:13px 16px}
.ma-cmp thead th:first-child{background:#123E63!important;color:var(--ma-baby);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase}
.ma-cmp td{padding:12px 16px;border-top:1px solid var(--ma-hair)!important;line-height:1.5}
.ma-cmp tbody tr:nth-child(even) td{background:#F7FBFE}
.ma-cmp td:first-child{font:600 .86rem var(--ma-display);color:#0F4C7E;width:24%}
@media (max-width:600px){
 .wp-block-post-content .ma-kasten{margin:1.6rem -18px!important;border-radius:0}
 .ma-cmp table,.ma-cmp tbody,.ma-cmp tr,.ma-cmp td,.ma-cmp caption{display:block!important;width:100%}
 .ma-cmp thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
 .ma-cmp table{box-shadow:none;border-radius:0;overflow:visible}
 .ma-cmp tr{margin:0 0 12px;border-radius:14px;box-shadow:0 0 0 1px var(--ma-hair);overflow:hidden;background:#fff}
 .ma-cmp tbody tr:nth-child(even) td{background:#fff}
 .ma-cmp td{border:0!important;padding:8px 14px}
 .ma-cmp td:first-child{width:100%;background:var(--ma-mist)!important;font-size:.8rem;letter-spacing:.06em;text-transform:uppercase}
 .ma-cmp td[data-l]:not(:first-child)::before{content:attr(data-l);display:block;font:700 .74rem var(--ma-display);color:var(--ma-cobalt);margin-bottom:2px}
 .ma-cmp td[data-l]:not(:first-child)+td{border-top:1px solid var(--ma-hair)!important}
}
```

**Barrierefreiheit:** Tabelle bleibt echte `<table>`; Kopfzeile auf dem Handy nur visuell versteckt (clip, nicht `display:none`) – Screenreader lesen sie weiter; Spaltenbezug zusätzlich als sichtbares Etikett (`data-l`), Farbe nie einziges Merkmal. Häkchen-Kachel und Ring-Marker rein dekorativ (CSS). Kontraste: Weiß auf Night 15:1, Baby auf #123E63 ≈ 8:1, #0F4C7E auf Weiß 9,1:1 bzw. auf Mist 7,6:1, Cobalt-Etikett auf Weiß 4,9:1 (fett, ergänzend), #22394E auf Weiß ≈ 12:1, Night auf Mist ≈ 14:1. Keine Animation, keine Google-Fonts (Sora/Lato lokal).

**HWG/Inhalt:** keine inhaltliche Änderung, nur Darstellung; Bildunterschrift „Allgemeine Einordnung, ersetzt keine ärztliche Untersuchung.“ nur bei Vergleichstabellen (per CSS `caption` bzw. vom Antwort-Seiten-Lauf gesetzt). Keine Werbung.

**Nutzen:** Die Kernaussage jeder Seite („Auf einen Blick“) wird als eigenes, hochwertiges Element erkannt und gelesen; Vergleichsseiten – der am schnellsten wachsende Seitentyp – sind auf dem Handy erstmals vollständig lesbar, ohne seitliches Wischen. Das senkt Absprünge, verlängert die Lesezeit und vermittelt bei der nächsten AdSense-Prüfung den Eindruck eines sorgfältig gestalteten Fachportals statt einer Textsammlung. Eine CSS-Änderung + ein kleines Skript wirken auf Hunderte Seiten.

**Prüfung nach Umsetzung:** eine Vergleichsseite DE (z. B. „Arthrose oder Arthritis?“) und EN, eine Werte-Seite (Tabelle darf nicht als ma-cmp erkannt werden), ein vertiefter Beitrag mit „Auf einen Blick“, eine Lexikon-Begriffsseite; Handy 400 px, Tastatur, Screenreader-Stichprobe, ohne JavaScript; wp_verify_rendered_page + Cache leeren; Undo über Customizer-Revision bzw. Undo-Token. Vergleichsbilder: Chat 14.12.2026 (vergleich_aufeinenblick_desk_2026-12-14.png, vergleich_aufeinenblick_mob_2026-12-14.png; Nachbildung mit Systemschrift und Beispieltext).

---

## Entwurf 17.12.2026 – Vollständige Search-Console-Daten für alle SEO-Läufe (Wachstum)

**Befund (17.12.2026):** `monsterinsights_get_search_queries` liefert nur die **ersten 30 Suchbegriffe in alphabetischer Reihenfolge** (Ausschnitt 19.11.–16.12. beginnt bei „denervierung …“, dann Ziffern „1.3 bilirubin“ … und endet bei „100 60 bp“). Die ausgewiesenen Summen (79 Impressionen, 6 Klicks, Ø-Position 42 in 28 Tagen) beziehen sich offenbar nur auf diesen Ausschnitt. Zum Vergleich: Die vollständige Search Console zeigte im November über Supermetrics **26.671 Impressionen in einer Woche** (14.–20.11.) mit Seiten wie „causes of dry eyes“ (3.316 Impr., Pos. 6,3). Folge: Die SEO-Läufe (SEO-Bestand 3×/Tag, SEO-EN 2×/Tag, Antwort-Seiten, Begriffsseiten, Lexikon-Einleitungen) optimieren seit Wochen fast nur Begriffe, die mit Ziffern oder „a“ beginnen (Akromegalie, AAV, 100/xx, 140/90, Bilirubin 1.3/1.5/2.3 – Protokolle R57–R65: „Ausschnitt endet bei …“), meist mit 1–5 Impressionen. Die Begriffe mit den meisten Impressionen und schwacher Klickrate sind für die Läufe unsichtbar.

**Vorschlag:** Einmal pro Woche (z. B. sonntags) ein kostenloser Export direkt aus der Google Search Console als Datenbasis für alle SEO-Läufe.

**Was Dr. Atalay selbst tun müsste (ca. 3 Min./Woche, kostenlos):**
1. search.google.com/search-console → Property `sc-domain:medizin-aktuell.eu` → „Leistung“ → Zeitraum „Letzte 28 Tage“, Häkchen bei Klicks, Impressionen, CTR, Position.
2. Oben rechts „Exportieren“ → „CSV herunterladen“ (ZIP mit Suchanfragen.csv, Seiten.csv, Länder.csv … – bis 1.000 Zeilen je Tabelle).
3. Die ZIP-Datei (oder Suchanfragen.csv + Seiten.csv) im Chat dieses Projekts hochladen bzw. dem Projekt hinzufügen und „GSC-Export“ dazuschreiben.

**Was Claude nach Freigabe übernimmt:**
- Aus dem Export eine kompakte Arbeitsliste `medizin-aktuell/GSC-TOP.md` erzeugen (ersetzt jede Woche die alte – Projektspeicher ist knapp): Top 60 Suchbegriffe nach Impressionen mit Position 4–30 und CTR < 2 %, Top 30 Seiten nach Impressionen, Zuordnung Begriff → Seiten-ID (DE/EN), Trennung DE/EN, Länder-Anteil DE/AT/CH vs. EN-Märkte.
- Die Aufgaben „SEO-Bestand“, „SEO EN“, „Antwort-Seiten“, „Begriffsseiten“ und „Buchstabenseiten“ so anpassen, dass sie zuerst GSC-TOP.md lesen und nur noch ergänzend das MonsterInsights-Tool nutzen (Änderung der Aufgaben-Texte, keine Website-Änderung).
- Tagesbericht: Impressionen/Klicks/Position aus dem jeweils letzten Export (mit Datum), statt der Ausschnitts-Summe.
- Wirkungskontrolle der bisher bearbeiteten Seiten mit vollständigen Daten (welche Titel/Beschreibungen haben die Klickrate wirklich verbessert?).

**Erwarteter Effekt (Schätzung, keine Garantie):** Dieselben ~15 SEO-Läufe pro Tag wirken auf Begriffe mit Hunderten statt 1–5 Impressionen. Bei Seiten auf Position 5–15 bringen bessere Titel/Beschreibungen und Antwortabsätze typischerweise eine deutlich höhere Klickrate; schon +0,5 Prozentpunkte CTR auf ~20.000 Impressionen/Woche wären ≈ 100 zusätzliche Google-Besucher pro Woche – mehr als die heutige organische Google-Reichweite insgesamt. Wichtigster Hebel für den Meilenstein 2.000 Besucher/Monat (Ende Januar) und für die AdSense-Neuprüfung (organischer Traffic auf Qualitätsseiten). Erste Wirkung 2–3 Wochen nach dem ersten Export messbar.

**Aufwand:** Dr. Atalay ca. 3 Min. pro Woche. Claude: 1 Lauf für Arbeitsliste + Anpassung der Aufgaben-Texte, danach automatisch je Export.

**Regeln/Risiken:** Kein Geld (Search-Console-Export ist kostenlos, kein Supermetrics-Abo), keine personenbezogenen Daten (Search Console enthält nur aggregierte Suchbegriffe), nichts an Dritte. Projektspeicher: nur die verdichtete GSC-TOP.md dauerhaft speichern, Rohdateien nicht im Projekt ablegen. Alternative ohne wöchentliche Handarbeit (später prüfen): kostenloser Google-Sheets-Export der Search Console, sobald ein Google-Drive-Connector verbunden ist.
