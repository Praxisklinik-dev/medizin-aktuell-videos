# Lexikon-Portal-Umbau 28.11.2026 (Freigabe Dr. Atalay, Vorschlag 23.11.)

Seiten: DE 2822 (/medizin-lexikon/), EN 5568 (/en/medical-encyclopedia/)

## Was geändert wurde (nur ergänzt, nichts gelöscht)
1. Direkt nach `<div class="ma-lex[ ma-lex-en]" id="ma-lex-portal">` eingefügt:
   - `<style id="ma-lexportal-css">` (alle Regeln mit `#ma-lex-portal` vorangestellt, keine Änderung am Zusatz-CSS 2465)
   - `<div class="ma-lexhero">` Kopf (Night-Verlauf), Kicker, Überschrift, Satz, Platz für das Suchformular, Chips „Häufig gesucht“/„Popular searches“ (Links `?q=…`, Suche liest den Parameter)
   - `<script id="ma-lexportal-js">`: verschiebt Formular und Intro in den Kopf, baut „Ausführlich erklärt“ im Browser zu Kacheln (`details.ma-lex-tile`, 4 Links sichtbar, „Alle n anzeigen“), Handy nur erste Kachel offen.
2. Vor `<section class="ma-lex-feature"` eingefügt: `<div class="ma-lexboxes">` mit „Werte nachschlagen“ (Blutdruck-Tabelle, Lp(a), HbA1c-Umrechner, Rechner) und „Wissen testen“ (Quiz).
3. Rank Math 2822: Beschreibung und OG-Titel auf „über 19.000 Begriffe“ korrigiert (vorher „2.300“).

## Suchindex wird erst bei Bedarf eingelesen (28.11.2026, 2. Schritt, Freigabe Dr. Atalay)
- DE: Header-Template-Part 2386, Skript `ma-lex-js`: `init()` ruft jetzt `lazyPortal(P)` statt `portal(P)`. `lazyPortal` liest den Index (JSON.parse ~1,15 MB) erst bei Fokus/Tippen/Antippen des Suchfelds oder der Fachgebiet-Auswahl, sonst im Leerlauf (requestIdleCallback, spätestens 4 s); bei `?q=` sofort.
- EN: Seite 5568, Skript `ma-lex-js-en`: letzte Zeile ruft `lazy()` statt `run0()` (gleiche Logik).
- Undo: 2386 → 9b5fc0f6b9c94da9ef5faa1888f22a5a, 8f90d1e533e952221cbbf099c7efdd84; 5568 → 496915bfc76e5b62b54fe32e48f7d5b3 (bis 01.12.).
- Lokal getestet (Playwright): Leerlauf, Chip-Klick, Tippen vor dem Leerlauf → Treffer korrekt, keine JS-Fehler.
- Hinweis für mk_portal.py (EN-Generator): Beim kompletten Neuaufbau von 5568 würde die alte Zeile zurückkommen → PORTAL_JS im Projekt nachziehen, falls je neu generiert wird.

## Befund (noch offen, nicht geändert)
- Auf jeder Beitragsseite lädt `ma-lex-js` für die automatische Lexikon-Verlinkung (`autolink`) einmalig das komplette Portal-HTML (/medizin-lexikon/, ~1,45 MB) im Leerlauf und speichert den Index 12 h im Browser. Für Erstbesucher auf dem Handy ist das der größte unnötige Datenverbrauch der Website. Lösung (Vorschlag): Index als kleine eigene Datei bereitstellen (z. B. eigene Seite nur mit den Index-Blöcken oder komprimierte Kurzfassung), dann lädt die Beitragsseite nur diese.

## Wichtig für die Lexikon-Läufe
- Inhalt von „Ausführlich erklärt“ (h3 + ul + `<!--MA-FEAT-..-->`), Index-Blöcke `ma-lex-idx` und `<!--MA-LEX-IDX-->` sind UNVERÄNDERT. Kacheln entstehen nur im Browser → Tiefen- und Nachzugs-Läufe arbeiten wie bisher.
- Neue h3-Gruppen werden automatisch zu Kacheln.
- Ohne JavaScript: alter Aufbau + neuer Kopf (Satz + Intro doppelt) – unkritisch.

## Rückgängig (Portal-Umbau)
- Undo-Tokens EN: bc5f7289a0f6eb4c229021efef828c9f, 0d66ff9566e490f6cbfd7f885363f3ea (bis 01.12.)
- DE: Schreibaufrufe meldeten „Bad Gateway“, Änderungen aber gespeichert (per dry_run geprüft) → Undo über WordPress-Revision oder die eingefügten Blöcke per wp_replace_in_page entfernen.

## Prüfung
- Gerendert 200, `.ma-lexhero` / `.ma-lexboxes` / `.ma-lexpop` vorhanden (DE, EN, DE ?q=Eisenmangel); Beitragsseite /karpaltunnelsyndrom/ nach Header-Änderung 200.
- Lokale Nachbildung (Playwright, Desktop 1280 + iPhone 13): keine JS-Fehler, 6/6 Kacheln gebaut; Handy-Seitenhöhe der Nachbildung ca. 1.750 px statt Linkwand.
- Echte Seite konnte nicht im Browser angesehen werden (Container erreicht die Website nicht) → Sichtprüfung durch Dr. Atalay auf dem Handy erbeten.
