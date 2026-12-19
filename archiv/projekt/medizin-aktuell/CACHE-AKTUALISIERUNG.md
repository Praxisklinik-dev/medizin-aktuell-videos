# Browser-Cache und Auto-Aktualisierung (12.12.2026)

## Befund
- Seiten-HTML wird mit `Cache-Control: public, max-age=2678400` (31 Tage) ausgeliefert. Der Header kommt von der GoDaddy-Hosting-Ebene (WordPress selbst sendet keinen; mit `?x=1` fehlte er vor dem Snippet-Test). Kein Cache-Plugin aktiv (nur Jetpack Boost ohne Seitencache, Object Cache Pro = Datenbank-Cache).
- Folge: Wiederkehrende Besucher sehen bis zu 31 Tage alte Fassungen (Texte, Titel, Design).

## Umgesetzt
- Kopf-Template 2386: `<script id="ma-fresh">` (vor `<style id="ma-lexx-css">`). Kommt eine Seite aus dem Browser-Speicher, lädt das Skript sie einmal pro Sitzung im Hintergrund neu vom Server und vergleicht `MA_BUILD` sowie `og:updated_time`/`article:modified_time`. Bei Unterschied: automatischer Neu-Laden.
- **Regel: Bei jeder Änderung an Kopf-Template, Design-CSS oder Skripten `MA_BUILD` erhöhen** (Format JJJJ-MM-TT + Buchstabe, aktuell `2026-12-12a`), damit alte Kopien erkannt werden.
- Wirkt nur für Kopien, die ab 12.12.2026 ca. 14:00 gespeichert werden. Ältere Kopien laufen spätestens nach 31 Tagen ab.

## Snippet-Test (12.12.2026, 14:45) – fehlgeschlagen
- Snippet 6 „Seiten-Cache Browser 5 Minuten“ (PHP, Frontend) von Dr. Atalay angelegt und aktiviert, sendet `Cache-Control: public, max-age=300, s-maxage=2678400, stale-while-revalidate=60`.
- Ergebnis: GoDaddy schreibt den Header um, ausgeliefert wird weiter `public, max-age=2678400`. Schlimmer: Jetzt bekommen auch Adressen mit `?…` den 31-Tage-Header (vorher keinen).
- Empfehlung: Snippet 6 deaktivieren („Speichern und deaktivieren“, nicht löschen). Kürzere Browser-Cache-Zeit für HTML nur über den GoDaddy-Support (Managed WordPress) möglich.

## Nebenbei
- AdSense: ads.txt-Status am 12.12.2026 „Autorisiert“ (Freigabestatus weiter „Wird vorbereitet“).
