# Shorts-Stil v5 (19.12.2026, Auftrag Dr. Atalay „Weg 1 starten“) – AB SOFORT STANDARD
Gleiche Datenfelder wie v4 (data.json, beispiel_lpa.json), aber rendern mit `CBX_PY=… python3 render_v3/build_v5.py data.json out.mp4` (Vorlage short_v5.html).
Neu automatisch in jeder Szene: leichte 3D-Kamerafahrt mit unscharfem Tiefen-Hintergrund, Zoom-Übergang mit kurzem Lichtblitz, wandernder Lichtschimmer, schwebende Lichtpunkte, Karten fliegen in 3D ein, aktives Untertitel-Wort springt, Pop-Sound bei Karten, Impact-Sound beim Urteil.
Neue vis-Typen (bevorzugt verwenden):
- `verdict` – Urteil-Stempel für Mythos-Checks: `"verdict":"no"|"yes"|"partly"`, optional `"word"` (eigener Stempeltext), `"note"` (Karte darunter). Ersetzt bei Mythos-Checks die alte check-Karte in Szene 2.
- `cups` – animierte Symbole in Reihe: `"n":4,"icon":"cup"|"glass"|"drop"|"pill"`, `"big"`, `"lab"`, `"note"`.
- `body` – Körper-Silhouette zeichnet sich, Organ leuchtet/pulsiert: `"organ":"heart"|"brain"|"kidney"|"lungs"|"stomach"|"eyes"|"skin"`, `"big"`, `"lab"`, `"note"`.
Pro Short mindestens 2 der neuen Typen einsetzen (verdict + cups oder body), sonst hook/genes/gauge/study/cta wie bisher. Muster: Mythos „Kaffee entwässert“ (19.12.2026).

# Shorts- und Titelbild-Stil v4 (freigegeben von Dr. Atalay am 15.12.2026)
- short.html = Stil v4 (Markenfarben Hellblau/Navy, Kreuz-Logo, scharfe Fotos oben mit Farbverlauf, Infokarten in der unteren Hälfte, markiertes Schlüsselwort, 3-Wort-Untertitel mit Markierung, Quellen-Etikett, Filmkörnung). Alter Stil: short_v3_alt.html.
- Datenfelder unverändert; Hervorhebungsfarbe in Daten: #8FD6FF (Akzent), #9FB3D1 (Vergleich), #FF6B6B (Warnung), #5EE0A8 (gut).
- Titelbilder: titelbild.html + titelbild.js (1200x675, Foto + Rubrik + Überschrift mit <em>Schlüsselwort</em> + Unterzeile). Für alle neuen Beiträge verwenden.

## Foto-Standard (gilt ab sofort, schon bei der Auswahl)
1. Thema sichtbar: Das Foto zeigt das Thema konkret (Behandlung, Untersuchung, Labor, Hände, Gerät, Körperregion) – keine Symbolbilder ohne Bezug, keine Schilder/Logos/fremde Texte, keine Firmenmarken.
2. Technik: mind. 1600 px breit (Shorts: mind. 1080 px hoch nutzbar), scharf, gut belichtet, kein Wasserzeichen, kein starkes Rauschen.
3. Bildaufbau: Hauptmotiv rechts oder mittig, ruhige Fläche links bzw. oben für Text; Hochformat-tauglicher Ausschnitt für Shorts.
4. Stimmung: natürlich, professionell, eher kühle/neutrale Töne (passt zu Navy/Hellblau); keine grellen Farben, keine Horror-/Blutbilder.
5. Menschen: keine erkennbaren Patienten in intimen oder belastenden Situationen, keine Vorher-nachher-Bilder, keine Personenfotos ohne passende Lizenz.
6. Lizenz: nur CC0, Public Domain oder CC BY (nie BY-SA); Urheber + Lizenz in credit und in der Beschreibung.
7. Pro Video 3–6 unterschiedliche Fotos (keine Wiederholung desselben Bildes in einem Short), aus mindestens 8 Kandidaten die besten wählen; vor dem Rendern Einzelbilder ansehen.

# Shorts-Stil v3 (19.11.2026)
Echte, lizenzfreie Fotos (assets/, über Workflow „Bilder-Clips-holen“) mit Kamerafahrt und Überblendung, animierte
Infografik-Karten (hook, genes, gauge, check, study, cta – in short.html, Funktion vis()), Story-Fortschrittsbalken,
Wort-für-Wort-Untertitel, Musik mit Ducking und Übergangs-Sounds, Endkarte mit Abonnieren.
Ablauf: Stimme je Szene mit voice/gen_voice.py (ein Absatz pro Szene), dann `python3 render_v3/build.py data.json out.mp4`
(System-Python mit Playwright; Wortzeiten über cbx-Python + faster-whisper). Nur Fotos mit CC0/Public Domain/CC BY (kein BY-SA);
Urheber stehen im Bild (credit) und gehören in die Videobeschreibung.

## Neue Umgebung (z. B. geplante Aufgabe)
1. Stimme einrichten laut voice/README.md (venv „cbx“). Pfad zum cbx-Python über Umgebungsvariable `CBX_PY` angeben (Standard /home/claude/cbx/bin/python).
2. System-Python braucht soundfile, scipy, numpy: `pip install --break-system-packages soundfile scipy numpy` (Playwright/Chromium sind vorinstalliert).
3. data.json nach beispiel_lpa.json: je Szene id, text (Untertitel = gesprochener Text), audio (WAV 24 kHz), photo (assets/<key>/NN.jpg), credit, vis (hook|genes|gauge|check|study|cta mit Feldern wie im Beispiel), optional source.
4. Fotos: Eintrag in assets/requests.json, Workflow „fetch-assets“ starten (gh workflow run fetch-assets.yml), danach git pull. Nur CC0/PD/CC BY.
5. Rendern: `CBX_PY=… python3 render_v3/build.py data.json out.mp4` (~15 Min.), Einzelbilder mit ffmpeg prüfen.
