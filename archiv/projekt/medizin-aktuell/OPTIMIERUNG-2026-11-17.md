# Optimierungsrunde 16./17.11.2026 (Auftrag: "Fang an bitte auch mit 1")

## 1. Meta-Anbindung (Facebook + Instagram)
- Repo medizin-aktuell-videos: upload/meta_post.py, .github/workflows/social-post.yml (alle 30 Min, cron 5,35), social/queue.json (27 Posts ab 17.11., je 30 Min nach dem YouTube-Short, FB-Linkpost + IG-Reel), social/state.json.
- Wartet auf Secrets META_PAGE_ID + META_PAGE_TOKEN (Dr. Atalay trägt selbst ein; Anleitung im Chat 16.11. 23:25). Ohne Secrets läuft der Workflow leer durch.
- Instagram-ID ermittelt das Skript selbst über instagram_business_account der Seite.

## 2./3. Handchirurgie-Cluster aufgewertet (Kurz gesagt, Auf einen Blick, Wann zum Arzt, FAQ, Quellen, Rank Math; Fachtext vollständig erhalten)
| DE | EN | Beitrag | Änderung |
|---|---|---|---|
| 1226 | 4823 | Tennisellenbogen | Patiententeil neu vor dem Fachteil; Coombes JAMA 2013 (Kortison 83 vs 96 % / Rückfall 54 vs 12 %); NHS; StatPearls; Titel/SEO „Tennisellenbogen“/„tennis elbow“; EN-Beitragsbild 1252 |
| 1075 | 5103 | Fingerbruch Grund-/Mittelglied | 20 defekte Bilder (adobeindd.com, Quelle offline) entfernt; Text als Fachteil erhalten; Patiententeil, Erste Hilfe, Notaufnahme-Warnzeichen, Heilung 6–8 Wochen (NHS 111 Wales); EN-Beitragsbild 4501 |
| 1110 | 4664 | Cross-Finger-Lappen | defektes Bild (adobeindd.com) durch Kurz-gesagt-Absatz ersetzt |
- Undo-Token 72 h vorhanden.

## Befunde ohne Änderung (Entscheidung Dr. Atalay)
- Zwei Cookie-Banner-Plugins aktiv: Real Cookie Banner UND WPConsent → nur eines behalten.
- Search Console: Supermetrics-Zugang (GW) nicht verbunden; Login-Link muss Dr. Atalay öffnen. Site Kit ist aktiv.
- Referrer aocr.org (35 Sitzungen Nov.) = Spam-Verdacht; viel Desktop-Traffic aus US/CN/SG.
- Cache: LiteSpeed/ForgeCache nicht aktiv; Jetpack Boost + Redis Object Cache Pro + GoDaddy-System-Plugin aktiv.
- Unbenutzte Altplugins: Getty Images (2023), Simple Glossary (2020).

## Nächste Kandidaten Hand-Cluster (neue Beiträge)
Kahnbeinbruch, Rhizarthrose, Schnellender Finger, Morbus Dupuytren, distale Radiusfraktur, Ganglion.
