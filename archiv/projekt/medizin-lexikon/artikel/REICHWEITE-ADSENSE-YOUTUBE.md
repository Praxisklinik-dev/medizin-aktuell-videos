# Reichweite, AdSense und YouTube – Stand 31.10.2026

## Befunde (technisch geprüft)
- Rank Math ist aktiv, gibt aber im ausgelieferten HTML **nichts** aus: keine Meta-Description, keine Open-Graph-/Twitter-Tags, kein JSON-LD (geprüft Startseite + Beitrag 4328; am 31.10. abends erneut bestätigt an 15 neuen Lexikon-Seiten: meta_description leer). In der DB gesetzte SEO-Meta wirken dadurch nicht.
- `/sitemap_index.xml` (Rank-Math-Sitemap) = 404. WordPress-Standardsitemap `/wp-sitemap.xml` funktioniert (200), `/sitemap.xml` leitet dorthin weiter.
- robots.txt ist minimal (24 Byte), ohne Sitemap-Zeile.
- RSS-Feed `/feed/` funktioniert.
- Site Kit by Google aktiv (AdSense/Search Console vermutlich darüber). Optionen nicht per MCP lesbar.
- ads.txt vorhanden (Ads.txt Manager): `google.com, pub-7971040712787115, DIRECT, f08c47fec0942fa0`.
- Einwilligung: Real Cookie Banner (Free) aktiv; Cookiebot installiert, aber inaktiv; Complianz nicht aktiv. Für personalisierte Anzeigen im EWR verlangt Google eine zertifizierte CMP mit TCF – prüfen, ob die Free-Version das leistet (sonst Pro oder Googles eigene CMP in AdSense „Datenschutz & Mitteilungen“).
- Besucher (GA4, 30 Tage, Stand 30.10.): ca. 80 Nutzer, 87 Sitzungen.

## Admin-Aufgaben (nur durch Görkem)
1. Rank Math: Dashboard → Einrichtungsassistent erneut durchlaufen; Module „Sitemap“ und „Schema“ aktivieren; prüfen, ob Meta-Ausgabe im Kopf erscheint.
2. Search Console (über Site Kit): Sitemap einreichen (`wp-sitemap.xml` oder nach Rank-Math-Fix `sitemap_index.xml`).
3. AdSense: Richtlinien-Center öffnen, konkreten Verstoß lesen, beheben, Überprüfung anfordern. Anzeigen erst nach Freigabe; Platzierung über Auto-Anzeigen in Site Kit.
4. AdSense „Datenschutz & Mitteilungen“: Google-CMP (EWR-Einwilligung, TCF) aktivieren oder Real Cookie Banner Pro mit TCF – nicht beides gleichzeitig.
5. YouTube-Kanal anlegen (Marken-Konto „Medizin Aktuell“), Website verknüpfen, Kanalbeschreibung mit Hinweis „Allgemeine Information, ersetzt keine ärztliche Beratung“.

## YouTube-Monetarisierung (YPP, Stand Recherche 31.10.2026)
- Bis 31.01.2027: 1.000 Abos + 4.000 Wiedergabestunden (365 Tage) ODER 10 Mio. Shorts-Aufrufe (90 Tage).
- Ab 01.02.2027 für neue Bewerber: 1.000 Abos + 8.000 Stunden ODER 20 Mio. Shorts-Aufrufe; Fan-Funding-Stufe unverändert (500 Abos + 3.000 Std. oder 3 Mio. Shorts-Aufrufe).
- Folge: Werbeeinnahmen von YouTube kommen frühestens in Monaten; kurzfristig nur über eigene Produkte (WUNDREPAIR) und Kooperationen. Quelle: ppc.land, 12.08.2026.

## YouTube-Produktion
- Pilot: Short 1080×1920, 41 s, „Wie sieht die Medizin 2031 aus?“ (Zukunft der Medizin, Teil 1). Design: Nachtblau/Babyblau, Poppins im Bild gerendert, Zeitachse 2031–2126, Quellen eingeblendet. Ohne Sprecher (keine TTS im Arbeitsbereich verfügbar).
- Skript: Scratchpad `video/short.py` (Szenenliste SC; pro Beitrag neue Szenen).
- Plan: zu jedem neuen Beitrag ein Short (KI-Reihe täglich bis 13.11.), später längere Erklärvideos zur Reihe. Zusätzlich: Shorts zu den ausführlichen Lexikon-Seiten (90 Stück, Ästhetik/Haut/Zahn).
- Offene Entscheidung: Ton (eigene Stimme / KI-Sprecher extern / nur Text + Musik aus der YouTube-Audiomediathek).

## Verkauf (31.10.2026)
- Schnellster Umsatzhebel: eigenes Produkt WUNDREPAIR (wundrepair.de, JUPHORA GmbH, Mettmann). Vorher: Impressum ergänzen (Handelsregister, USt-ID), Heilaussage „Förderung der Wundheilung“ in Meta-Beschreibung entfernen (Kosmetik). Offen: Preis, Größe, INCI für Shop- und Amazon-Texte.
