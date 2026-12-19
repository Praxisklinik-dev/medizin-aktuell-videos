# YouTube: Serien und Short-Regeln (freigegeben von Dr. Atalay am 05.11.2026, „alle freigeben“)

## Grundregel (Anweisung Dr. Atalay, 05.11.2026)
**Jeder Beitrag soll ein YouTube-Video bekommen.** Zu jedem neuen Nachrichten-/Themenbeitrag (DE+EN) wird ein Short mit der v2-Pipeline produziert (pipeline/BRIEF_REMAKE.md; neues Kit in scene2.html per `<script src="kits_<kit>.js">` eintragen!), gerendert, hochgeladen, über Metricool auf YouTube eingeplant und nach Veröffentlichung in DE- und EN-Beitrag eingebettet. Lexikon-Einzelseiten und Rechner zählen nicht als Beiträge.

## Upload-Weg (seit 05.11.2026, ohne Dr. Atalay)
1. Fertige MP4 in das öffentliche GitHub-Repository **Praxisklinik-dev/medizin-aktuell-videos** (Ordner `shorts/`) committen und pushen (in der Sitzung per add_repo mit access „push“ anhängen, Commit-Autor `Claude <noreply@anthropic.com>`).
2. In Metricool (Brand 7786103, Kanal @medizin-aktuell) createScheduledPost mit media = `https://raw.githubusercontent.com/Praxisklinik-dev/medizin-aktuell-videos/main/shorts/<datei>.mp4` – Metricool kopiert die Datei selbst (static.metricool.com). youtubeData: type short, privacy public, category EDUCATION, madeForKids false, isAiGeneratedContent true; Titel mit „#Shorts“.
3. Englische .srt-Untertitel lädt Dr. Atalay bei Bedarf in YouTube Studio hoch (über Metricool nicht möglich).
- Alter Weg (Mediathek-Upload durch Dr. Atalay) nur noch als Notlösung.
- GitHub-Konto „Praxisklinik-dev“ (E-Mail Praxisklinik@dratalay.de), Claude-App installiert, Konnektor „GitHub-Integration“ in claude.ai verbunden. Neue Repositories kann Claude nicht selbst anlegen.

## Umgesetzte Beitrags-Shorts
- 05.11.2026: short_msf_aktuell_v2 (Beitrag 11612/11617, 50 s) → YouTube 06.11.2026 12:00; short_msf_aachen_v2 (11613/11618, 54 s) → YouTube 07.11.2026 12:00. Texte in texte/yt_short_msf_*.md. Einbettung in Beiträge nach Veröffentlichung.

Gilt für alle neuen Shorts ab Woche 3 (Skripte: medizin-aktuell/SKRIPTE_Woche3_ENTWURF.md – Freigabe der einzelnen Skripte steht noch aus). Ergänzt UEBERGABE_YouTube_Pipeline.md (Produktion v2, Stimme, Untertitel) – dort Stehendes bleibt gültig.

## Die 5 Serien (je eigene Playlist, DE-Titel + EN-Titel)
| Serie | Inhalt | Quelle für Inhalte | Takt |
|---|---|---|---|
| **Mythos-Check** / Myth check | Eine verbreitete Behauptung, Urteil richtig / teilweise / falsch, 1 Studie als Beleg | Mythos-Check-Beiträge (Mo/Mi/Fr, Aufgabe 16:19) | 2×/Woche |
| **1 Begriff in 30 Sekunden** / One term in 30 seconds | Ein Lexikonbegriff: was ist es, wofür wichtig, 1 Zahl | Begriffsseiten (täglich 10:23) | 2×/Woche |
| **Quizfrage** / Quiz question | Frage einblenden, 3 s Pause zum Mitraten, Auflösung + 1 Satz Erklärung | Quiz-Pool (nur d0/d1) | 1×/Woche |
| **Neu aus der Forschung** / New in research | Eine Studie/Zulassung der Woche, mit Einordnung der Aussagekraft (Studien-Ampel) | „Woche in der Medizin“ (So 17:23) | 1×/Woche |
| **Arzt checkt Trend** / A doctor checks the trend | Gesundheitstrend aus Social Media, fachlich eingeordnet | eigene Recherche, Beitrag DE/EN zuerst | 1×/Woche |

Zusammen 7 Shorts/Woche = 1 pro Tag (bisheriger Takt bleibt).

## Regeln für jeden Short
1. **Hook im ersten Satz (0–2 s):** Frage oder überraschende Aussage, kein „Hallo“, kein Logo-Intro. Beispiel: „Kriegt man von nassen Haaren eine Erkältung?“
2. **Länge 20–40 s** (Ausnahme bis 59 s bei Forschung). Ein Gedanke pro Short.
3. **Text auf dem Bild:** Kernaussage groß, max. 6 Wörter je Einblendung; Untertitel DE als Karaoke, EN als .srt (nicht eingebrannt).
4. **Ende (letzte 3 s):** Endkarte „Mehr auf medizin-aktuell.eu“ + „Abonnieren“; bei Serien: „Nächste Folge: …“.
5. **Beschreibung:** 1. Zeile = Aussage in einem Satz; Link zum DE- und EN-Beitrag; Quellen; Hashtags #Medizin #Gesundheit + Serien-Hashtag (#MythosCheck, #MedizinLexikon, #Medizinquiz, #Forschung, #ArztChecktTrend).
6. **Angehefteter Kommentar:** Link zum Beitrag + Frage an die Zuschauer (fördert Kommentare).
7. **Titel:** max. 60 Zeichen, Frage oder klare Aussage, kein Clickbait, keine Heilversprechen. Englischer Titel/Text immer mit.
8. **Recht:** HWG beachten (keine Werbung für verschreibungspflichtige Arzneimittel, nur Wirkstoffnamen), keine Heilversprechen bei Kosmetik, keine Bilder realer Personen ohne Rechte, keine fremden Logos/Markenzeichen, kein „Medizinisch geprüft von …“. Eigene Produkte nur mit „Anzeige“.
9. **Erfolgsmessung (Metricool, wöchentlich im Bericht):** Ansehdauer in %, Abos pro Short. Serie mit der besten Durchschnitts-Ansehdauer nach 4 Wochen öfter bringen.

## Weitere Kanäle
- **Reels/TikTok/Facebook Reels:** dieselben Shorts über Metricool. Voraussetzung: Dr. Atalay verbindet Instagram, TikTok und Facebook in Metricool (Login selbst).
- **Längere Videos:** ab 50 Abonnenten 1 Video/Woche (3–6 Min.) aus bestehenden Beiträgen, Kapitelmarken, Endbildschirm mit 2 Shorts der Serie.

## Quellen (Best Practice)
- YouTube-Hilfe: Get started creating YouTube Shorts – https://support.google.com/youtube/answer/10059070
- YouTube-Hilfe: YouTube Shorts upload tips – https://support.google.com/youtube/answer/12921536
- YouTube-Hilfe: Playlists erstellen und verwalten – https://support.google.com/youtube/answer/57792
- YouTube-Hilfe: Get health information on YouTube (Gesundheitsquellen, Info-Labels) – https://support.google.com/youtube/answer/9795167
