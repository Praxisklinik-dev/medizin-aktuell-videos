# Linkprüfung Medizin-Lexikon – 02.12.2026

## Geprüft
- 26 Buchstabenseiten + Portal (ID 2822), 20.344 Artikel, 20.344 Index-Einträge
- 35.338 interne „Siehe auch“-Anker: 0 kaputt, 0 falsche Buchstabenseite
- Index ↔ Artikel: 0 Index-Einträge ohne Artikel, 0 Artikel ohne Index, 0 doppelte Slugs/IDs
- 590 „Ausführlich erklärt“-Links: 366 auf Buchstaben-Unterseiten, 219 auf Portal-Unterseiten, 5 auf Blogartikel → alle Ziele existieren (Blogartikel per Render-Check HTTP 200)

## Gefunden & behoben (verwaiste Ratgeberseiten ohne Lexikon-Link)
- /c/ct/ → Link im Eintrag „Computertomographie (CT)“ (+ Vergleichsseite, + Siehe auch MRT/Sonographie)
- /m/mrt/ → Link im Eintrag „Magnetresonanztomographie (MRT)“ (+ Vergleichsseite, + Siehe auch CT/Sonographie)
- /u/untersuchungsverfahren-vergleich/ → von CT und MRT verlinkt
- /d/darmflora/ → Link im Eintrag „Mikrobiom“
- /b/blutdruck-tabelle/ → Link im Eintrag „Blutdruckmessung“
- /a/anteroseptaler-infarkt/ → Link im Eintrag „Vorderwandinfarkt“
- /pigmentflecken/ → Link im Eintrag „Lentigo solaris“
- /a/adenose-der-brust/, /a/akzessorische-brustdruese/ → neue Lexikoneinträge „Adenose der Brust“ und „Akzessorische Brustdrüse“ (Seite A + Index)

## Bewusst unverändert
- /medizin-lexikon/eisenmangel/ ist noindex (Dublette zu /e/eisenmangel/) – kein Link nötig
- Entwürfe 4573 (Vitiligo) und 4577 (Wurzelbehandlung) sind unveröffentlichte Dubletten

## Hinweise
- Buchstabenseiten A und P liefern >1 MB HTML aus → Ladezeit/Core Web Vitals im Blick behalten (ggf. Seiten teilen oder Lazy-Rendering)
- Zwei Index-Uploads meldeten „Bad Gateway“, wurden aber gespeichert → bei Fehlern immer erst prüfen, nie blind wiederholen
