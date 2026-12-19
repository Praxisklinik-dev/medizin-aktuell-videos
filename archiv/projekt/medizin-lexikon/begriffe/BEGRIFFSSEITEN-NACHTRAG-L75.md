# Nachtrag zu BEGRIFFSSEITEN.md – Lauf 75 (19.12.2026, vormittags)

Gehört zur Tabelle „Stand“ in `medizin-lexikon/begriffe/BEGRIFFSSEITEN.md` (zusammen mit L53–L74 beim nächsten vollständigen Rückschrieb übernehmen). Erster Lauf nach der Strategie „Volles Tempo – Seiten mit Lesern zuerst“ (STRATEGIE-QUALITAET-VOR-MENGE.md).

## Stand-Zeile Lauf 75

| Datum | DE | EN | Begriffe |
|---|---|---|---|
| 19.12.2026 (Lauf 75, 8 Begriffe, 650–900 Wörter) | 8 | 8 | Prellung/Kontusion (31464/31474 c/contusion-bruise), Erythrozyten (31481/31490 e/erythrocytes-red-blood-cells), Reisekrankheit/Kinetose (31466/31472 m/motion-sickness), Nykturie (31480/31488 n/nocturia), Zahnen (31465/31473 t/teething), Neugeborenengelbsucht (31482/31489 n/neonatal-jaundice), Rivaroxaban (31470/31478 r/rivaroxaban), Penicillin (31486/31494 p/penicillin) – alle mit ma-warn, ma-faq (4–5 Fragen) und „Alltag und Selbsthilfe“. Typen: 4 MedicalCondition (Prellung, Reisekrankheit, Zahnen, Neugeborenengelbsucht), 1 MedicalSignOrSymptom (Nykturie), 1 MedicalTest (Erythrozyten, Beispieltabellen gesundheit.gv.at bzw. MedlinePlus, laborabhängig; inkl. Erythrozyten im Urin), 1 Drug (Rivaroxaban, nur INN), 1 DrugClass (Penicillin, Schwerpunkt Penicillinallergie/De-Labelling nach NICE CG183 und AWMF 061-032). Wörter DE/EN: Prellung 874/887, Erythrozyten 861/870, Reisekrankheit 814/883, Nykturie 866/880, Zahnen 820/883, Neugeborenengelbsucht 819/871, Rivaroxaban 833/889, Penicillin 876/881. Auswahl: Search Console (30 Tage) 88 Impressionen, 9 Klicks – einziger Treffer auf einen freien Kandidaten „10 erythrozyten im urin“ (1 Impr.) → Erythrozyten; übrige 7 nach eindeutig häufiger Alltags-Suchnachfrage (Verletzung, Baby/Kleinkind, Reise, häufige Medikamente, nächtliches Wasserlassen). Vor dem Schreiben je Begriff beste DE/EN-Seiten per WebSearch gesichtet (nur Themenabdeckung). Doppelungsprüfung per wp_search DE/EN (keine Themen-/Begriffsseite; Hämatom 22142, Rippenfraktur 20501, Übelkeit/Erbrechen, Antihistaminika 22145, Apixaban 24033, APS 21846, Amoxicillin 14868, Scharlach-Vergleich 22444, Retikulozyten/MCV/Hämatokrit/Hämaturie, Bilirubin 8617, Prostatavergrößerung/Dranginkontinenz nur verlinkt). Nicht wählbar (ma-lex-more vorhanden, 19.12. geprüft): muskelfaserriss, sonnenallergie, cortisol. Kinderseiten aller 12 Eltern ohne Slug-Konflikt. Texte über 4 Schreib-Subagenten (build.py Lauf 71, TODAY 2026-12-19), Entwurfs-Anlage inline über 4 Upload-Subagenten (sha256-Referenz erneut als „Credential“ abgelehnt), content_length = Bytes bei allen 16, Slugs ohne „-2“; ma_translation_of bei 31473/31474/31478 zunächst mit Anführungszeichen gespeichert, von den Agenten korrigiert. Veröffentlichung zentral (ohne Ablehnung). ma-lex-more DE und EN bei allen 8 gesetzt (16 Ops, expected_count 1, Deltas byte-genau; EN-C 5575, EN-M 5585, EN-P 5588 je 1× 502, per dry_run als gespeichert bestätigt). Render-Check 200 (prellung .ma-warn, erythrozyten .ma-faq, EN neonatal-jaundice .ma-warn, rivaroxaban .ma-faq). Nachrüstung: nichts offen (Stichprobe dry_run 15150 Mumps DE ma-faq 1, 15157 EN ma-warn 1). |

**Gesamt nach Lauf 75:** DE 656, EN 655 (je +4 Entwurf Lauf 44).

Paket: `medizin-lexikon/begriffe/b_2026_12_19.json` (kompakt, 22 KB).

## Vergeben / weiterhin frei
- **Vergeben 19.12. (Lauf 75):** prellung, erythrozyten, reisekrankheit, nykturie, zahnen, neugeborenengelbsucht, rivaroxaban, penicillin.
- **Weiterhin frei (aus L74-Liste, noch nicht vergeben):** polyurie, pharyngitis, pantoprazol, hitzeerschopfung, hitzewallungen, hydrochlorothiazid, metoprolol, milchschorf (Seborrhoische Dermatitis 5512 prüfen), rhinitis, ramipril, thrombozyten, tramadol/tilidin, teerstuhl (Hämatochezie 30615 grenzt ab), tinea, tendinitis, teratom, parasthesie, nierenschmerzen; neu gesehen ohne ma-lex-more: muskelzerrung (Muskelfaserriss-Tiefe prüfen).

## Offen (Lauf 75)
- Prellung: Kühldauer 15–20 min, „Wärme nach 1–2 Tagen“, Steißbein-Dauer, Myositis ossificans, Kompartment-Warnzeichen teils Fachwissen.
- Erythrozyten: DE/EN-Beispieltabellen aus unterschiedlichen Quellen (als laborabhängig gekennzeichnet); Polyzythämie-Warnzeichen und Dehydratations-Mechanismus nur MSD-Profi (nicht zitiert).
- Reisekrankheit: MSD-EN-Patientenseite nur per Suche; „Mal de débarquement“ als Begriff ohne zitierte Quelle; Schwangerschaft nur „ärztlich beraten“.
- Nykturie: gesundheit.gv.at-Lexikon nur per Suche; DE-Quellenliste enthält eine englischsprachige NHS-Wales-Seite (Swansea) – ggf. durch DGU/AWMF ersetzen; Miktionstagebuch DE „meist 3 Tage“, EN „2–3 Tage“.
- Zahnen: „kein Zahn bis weit ins zweite Lebensjahr“ ohne Zahl; Fiebergrenze 38 °C (MSD).
- Neugeborenengelbsucht: AWMF 024-007 (2015) abgelaufen/in Überarbeitung – bei Neufassung Link aktualisieren; „Vorstellung innerhalb 24 h bei hellem Stuhl“ nach DGKJ/GPGE-Fachinfo (nicht zitiert).
- Rivaroxaban: EMA-Fachinfo über generische EPAR-PDF; Induktoren (Rifampicin, Antiepileptika) und Zahn-Eingriffe ohne Pause aus Fachwissen; MHRA-GALILEO-Quelle wegen Markenname in URL entfernt.
- Penicillin: AWMF 061-032 (2019) abgelaufen/in Überarbeitung; Allergie-Zahlen nach NICE-Formulierung (ca. 10 % geben Allergie an, < 10 % davon bestätigt); Pfeiffer-Exanthem und MTX-Mechanismus Fachwissen.
- Lauf-44-Entwürfe (20722/20728, 20735/20743, 20724/20732, 20740/20746) weiterhin unveröffentlicht – nicht angefasst.
