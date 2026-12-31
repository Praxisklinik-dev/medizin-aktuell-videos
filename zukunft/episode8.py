# Zukunft der Medizin – Folge 8 (KW 53/2026): Inhalt der Sendung
# Grundlage: Beitrag https://medizin-aktuell.eu/zukunft-der-medizin-folge-8-kw-53-2026/ (31.12.2026)
# Stimme v5: jeder Eintrag in sents = ein kleiner Absatz (1–2 Sätze) als (Sprechtext, Untertitel).
# Für die Länge ≤ 5 Min. gestrichen (nur Einblendung): 1.607-Frauen-Absatz, Altos „kein Wirkstoff“, Paradromics Michigan-Absatz.
# Sprechstil nach SPRECHSTIL-VIDEOS.md: frei überleiten, Folientitel nicht ablesen, Firmennamen nur in der Einblendung.
EP={'nr':8,'kw':'KW 53/2026','date':'31. Dezember 2026'}
S=[]
def sl(rub,lay,head,facts,gfx,sents,sub=''): S.append(dict(rub=rub,lay=lay,head=head,sub=sub,facts=facts,gfx=gfx,sents=sents))
def same(*t): return [(x,x) for x in t]
sl(0,'title','Zukunft der Medizin',[],'title',[('','')])
sl(0,'overview','Diese Woche',['Gentherapie','KI gegen Krebs','Longevity','Technik für mehr Lebensqualität'],'tiles',same(
 'Willkommen zur achten Folge von Zukunft der Medizin, der letzten in diesem Jahr.',
 'Diesmal geht es um Zellen, die sich vor dem Immunsystem verstecken sollen, um eine KI, die bei Brustkrebs mitentscheidet, um alternde Blutgefäße und um ein Hirnimplantat in der entscheidenden Studie.'))
# 1 Gentherapie
sl(1,'card','Gentherapie',[],'card',[('','')],sub='Inselzellen, die sich vor dem Immunsystem verstecken')
sl(1,'split','Gen-editierte Inselzellen',['Sana Biotechnology (Seattle): SC451','Aus Stammzellen gezüchtete Inselzellen','3 Gen-Änderungen: unsichtbar für die Abwehr','Eingebauter Sicherheitsschalter'],'islets',[
 ('Bei Typ-1-Diabetes zerstört das eigene Immunsystem die Zellen, die Insulin bilden. Ein Unternehmen aus Seattle will sie ersetzen, ohne dass das Immunsystem dauerhaft gedämpft werden muss.',
  'Bei Typ-1-Diabetes zerstört das eigene Immunsystem die Zellen, die Insulin bilden. Ein Unternehmen aus Seattle will sie ersetzen, ohne dass das Immunsystem dauerhaft gedämpft werden muss.'),
 ('Dafür werden Stammzellen im Labor genetisch verändert, sodass die Abwehr sie kaum noch erkennt. Ein eingebauter Notschalter kann die Zellen bei Bedarf wieder entfernen.',
  'Dafür werden Stammzellen im Labor genetisch verändert, sodass die Abwehr sie kaum noch erkennt. Ein eingebauter Notschalter kann die Zellen bei Bedarf wieder entfernen.')])
sl(1,'split','Was bedeutet das?',['FDA: Studie freigegeben (21.12.2026)','Phase 1/2, rund 12 Erwachsene','Vorgänger: 1 Patient, ≥ 14 Monate eigenes Insulin','Noch keine Ergebnisse zu SC451'],'timeline8',same(
 'Am 21. Dezember hat die US-Behörde eine erste Studie mit rund 12 Erwachsenen freigegeben. Beim Vorgänger bildete ein einziger Patient mindestens 14 Monate lang eigenes Insulin, doch für die neuen Zellen gibt es noch keine Ergebnisse.'))
sl(1,'portrait','YolTech Therapeutics',['Shanghai (China)','YOLT-203: Gen-Schere in Lipid-Nanopartikeln','Primäre Hyperoxalurie Typ 1 (PH1)','Zulassungsstudie PHOEN1X: erste Gabe (Dez. 2026)'],'p_yoltech',same(
 'Im Porträt: ein Gen-Editing-Unternehmen aus Schanghai. Es kümmert sich um eine seltene Erbkrankheit, bei der die Leber zu viel Oxalat bildet und so die Nieren schädigt.',
 'Eine einzige Infusion soll in der Leber ein Gen abschalten, das an dieser Überproduktion beteiligt ist. In zwei frühen Studien mit 11 Teilnehmenden sank das Oxalat im Urin um gut die Hälfte.',
 'Jetzt hat die große Studie begonnen, die zur Zulassung führen soll. Die bisherigen Zahlen stammen allerdings vom Unternehmen selbst.'))
# 2 KI
sl(2,'card','KI gegen Krebs',[],'card',[('','')],sub='Chemotherapie bei Brustkrebs: ja oder nein?')
sl(2,'split','KI liest das Gewebe',['PreciseDx (New York) mit NSABP Foundation','Daten der Studie NSABP B-20','1.607 Frauen, früher Brustkrebs','Mittlere Beobachtung: 14,2 Jahre'],'nsabp',same(
 'Bei frühem Brustkrebs stellt sich oft eine schwierige Frage: Braucht die Patientin zusätzlich eine Chemotherapie? Ein Unternehmen aus New York lässt dafür eine KI Gewebeschnitte unter dem Mikroskop bewerten.',
 'Frauen mit hohem KI-Risiko profitierten deutlich von der Chemotherapie: Nach 10 Jahren waren 12 Prozentpunkte mehr von ihnen frei von Fernmetastasen.'))
sl(2,'split','Wie belastbar ist das?',['Rückblickende Auswertung alter Studiendaten','Meldung des Unternehmens','Fachartikel: Angaben nicht vollständig','Prospektive Prüfung nötig'],'retro',same(
 'Allerdings ist das eine Rückschau auf alte Daten, und die Meldung stammt vom Unternehmen. Ob die KI im Alltag bessere Entscheidungen ermöglicht, müssen neue Studien zeigen.'))
sl(2,'portrait','Mayo Clinic: REDMOD-Team',['Rochester (Minnesota), Team um Ajit Goenka','KI sucht Bauchspeicheldrüsenkrebs auf CT-Bildern','Treffer: ca. 73 % (KI) gegen ca. 39 % (Fachärzte)','Fachblatt „Gut“ (2026), rückblickend'],'p_mayo',same(
 'Im Porträt: ein Forschungsteam der Mayo Clinic in Minnesota. Es sucht auf ganz normalen CT-Bildern nach den frühesten Spuren von Bauchspeicheldrüsenkrebs, der oft erst sehr spät entdeckt wird.',
 'Auf älteren Aufnahmen von später Erkrankten fand die KI etwa drei von vier Fällen, Fachärzte nur rund vier von zehn. Im Mittel kam der Hinweis gut ein Jahr vor der Diagnose.',
 'Der Haken: Fast jede fünfte gesunde Person bekam einen Fehlalarm. Deshalb soll nun eine Studie folgen, die Menschen nach vorne begleitet.'))
# 3 Longevity
sl(3,'card','Longevity',[],'card',[('','')],sub='Wie Blutgefäße altern')
sl(3,'split','Der Gefäß-Alterungsatlas',['Universität Aarhus (Dänemark), Fachblatt „Aging“','Ca. 1,3 Mio. Zellen der Gefäßinnenwand','Mäuse, 3 bis 23 Monate, 8 Organe','Auswertung vorhandener Daten'],'endo',same(
 'Blutgefäße altern, aber nicht überall gleich schnell. Das berichtet ein Team der Universität Aarhus in Dänemark im Fachblatt Aging.',
 'Die Forschenden werteten vorhandene Daten von rund 1,3 Millionen Zellen aus der Innenwand der Gefäße aus. Sie stammen von Mäusen im Alter von 3 bis 23 Monaten, aus 8 verschiedenen Organen.'))
sl(3,'split','Altern in Schüben',['Leber: frühe Änderungen mit 6 Monaten','Niere: Abwehr-Gene steigen (6–16 Monate)','Herz: zwei getrennte Umbruchphasen','Nur Mäuse, Bestätigung nötig'],'organs',same(
 'In der Leber änderte sich der Stoffwechsel der Gefäßzellen schon früh. In der Niere stiegen später Abwehrsignale an, und das Herz zeigte zwei getrennte Umbruchphasen.',
 'Altern verläuft hier also eher in Schüben als gleichmäßig. Aber es sind Mäuse, und die Befunde müssen erst bestätigt werden.'))
sl(3,'portrait','Altos Labs',['Redwood City (Kalifornien), gegründet 2022','Start mit 3 Mrd. US-Dollar zugesagtem Kapital','Standorte: San Francisco, San Diego, Cambridge (UK)','Zell-Verjüngung, noch kein Wirkstoff in Studien am Menschen'],'p_altos',same(
 'Im Porträt: eines der finanzstärksten Longevity-Unternehmen der Welt, aus Kalifornien. Es startete Anfang 2022 mit zugesagten 3 Milliarden Dollar und forscht auch im englischen Cambridge.',
 'Die Idee: alte Zellen teilweise umprogrammieren, damit sie wieder jünger arbeiten. Eine Leberzelle soll dabei eine Leberzelle bleiben.'))
# 4 Lebensqualität
sl(4,'card','Technik für mehr Lebensqualität',[],'card',[('','')],sub='Den Computer mit Gedanken steuern')
sl(4,'split','Hirnimplantat bei ALS',['Neuralink: Zulassungsstudie LINK','Erster Eingriff: University of Miami (Dez. 2026)','Bis zu 20 Erwachsene mit ALS','1.024 Elektroden auf 64 dünnen Fäden'],'link',same(
 'Menschen mit der Nervenkrankheit ALS verlieren nach und nach die Kontrolle über ihre Muskeln. Ein Hirnimplantat soll ihnen helfen, einen Computer allein mit Gedanken zu bedienen.',
 'Kurz vor Weihnachten meldete ein Unternehmen aus Kalifornien: Der erste Teilnehmer seiner Zulassungsstudie hat das Implantat erhalten, operiert in Miami.'))
sl(4,'split','Was wird geprüft?',['Nach 90 Tagen: Sicherheit','Klicken, Scrollen, Schreiben am Bildschirm','Keine Vergleichsgruppe','Bisher nur Angaben des Unternehmens'],'cursor',same(
 'Bis zu 20 Erwachsene sollen teilnehmen. Nach 90 Tagen wird geprüft, wie sicher das Gerät ist und wie gut sie damit klicken, scrollen und schreiben können. Ergebnisse gibt es noch keine.'))
sl(4,'portrait','Paradromics',['Austin (Texas)','Connexus: 421 Elektroden auf der Hirnoberfläche','Kabellose Übertragung durch die Haut','Studie Connect-One: erste Patientin (Juni 2026)'],'p_paradromics',same(
 'Im Porträt: ein Neurotechnik-Unternehmen aus Austin in Texas. Sein Implantat trägt 421 feine Elektroden und schickt die Signale kabellos durch die Haut nach außen.',
 'Die Studie prüft vor allem die Sicherheit. Ob das Implantat im Alltag hilft, ist noch nicht gezeigt.'))
sl(0,'outro','Bis nächste Woche',['Alle Quellen und Hintergründe: medizin-aktuell.eu'],'outro',same(
 'Alle Quellen und Hintergründe finden Sie auf medizin-aktuell.eu. Kommen Sie gut ins neue Jahr, und bis nächste Woche.'))
