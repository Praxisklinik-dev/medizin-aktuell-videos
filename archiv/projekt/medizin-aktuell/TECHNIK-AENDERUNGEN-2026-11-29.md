# Technik-Änderungen 29.11.2026 (Nacht)

1. Header-Template-Part 2386, Skript `ma-lex-js`, Funktion `loadIdx` (automatische Lexikon-Links in Beiträgen):
   - Browser-Zwischenspeicher des Lexikon-Index von 12 Stunden auf 7 Tage verlängert (`432e5` → `6048e5`). Neue Begriffe erscheinen in den Auto-Links höchstens 7 Tage später; Lexikon-Seiten selbst sind nicht betroffen.
   - Bei „Datensparmodus“ oder sehr langsamer Verbindung (2G) wird das 1,45-MB-Portal für die Auto-Links nicht nachgeladen (Beitrag bleibt vollständig, nur ohne automatische Lexikon-Links).
   - Undo: 2632aca1fd927ea52a19c07b0a19c046 (bis 02.12.). Geprüft: /denervierung-nach-wilhelm/ 200.
2. Repo medizin-aktuell-videos, remake/list.json: neuer Eintrag nr 64 (art „neu“) – Short zum Beitrag Karpaltunnelsyndrom 19137/19139, als nächster offener Eintrag eingereiht (Commit ea50649). Die Remake-Aufgabe (4× täglich) erstellt ihn im nächsten Lauf und bettet ihn vor „Quellen“/„Sources“ ein.

Offen (Vorschlag): Index für Auto-Links als eigene kleine Datei statt komplettes Portal – braucht Abstimmung mit den Lexikon-Läufen (Index-Blöcke werden in 2822 gepflegt).
