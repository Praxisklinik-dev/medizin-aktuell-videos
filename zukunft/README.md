# Zukunft der Medizin – Wochenmagazin (Video)
- build.py: Renderer (Stimme v5 aus fertigen WAV-Dateien in ./vo, 0,42 s Pause). Aufruf: `python3 build.py episode7`
- episodeN.py: Inhalt je Folge; gfxN.py: schematische Grafiken je Folge.
- vo_jobs/: je Absatz eine JSON-Datei für voice/gen_voice.py (GENAU EIN Eintrag pro Aufruf).
- Anleitung und Protokoll: claude.ai-Projekt, medizin-aktuell/zukunft-der-medizin/ANLEITUNG.md
- Folge 7 (KW 52/2026): 4:59 min, 32 Absätze (Scores ≥ 0,85), videos/zukunft_folge_7.mp4.
- Folge 8 (KW 53/2026): 4:59 min, 26 Absätze (Scores ≥ 0,85, min. 0,88), videos/zukunft_folge_8.mp4. Aufruf: `VO=vo8 TITLE_S=3.2 CARD_S=2.0 python3 build.py episode8`; Absatzdateien in vo_jobs8/.
