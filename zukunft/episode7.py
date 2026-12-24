# Zukunft der Medizin – Folge 7 (KW 52/2026): Inhalt der Sendung
# Grundlage: Beitrag https://medizin-aktuell.eu/zukunft-der-medizin-folge-7-kw-52-2026/ (24.12.2026)
# Stimme v5: jeder Eintrag in sents = ein kleiner Absatz (1–2 Sätze) als (Sprechtext, Untertitel).
# Schwierige Firmen-/Krankheitsnamen nur in der Einblendung, im Sprechtext umschrieben.
EP={'nr':7,'kw':'KW 52/2026','date':'24. Dezember 2026'}
S=[]
def sl(rub,lay,head,facts,gfx,sents,sub=''): S.append(dict(rub=rub,lay=lay,head=head,sub=sub,facts=facts,gfx=gfx,sents=sents))
def same(*t): return [(x,x) for x in t]
sl(0,'title','Zukunft der Medizin',[],'title',[('','')])
sl(0,'overview','Diese Woche',['Gentherapie','KI gegen Krebs','Longevity','Technik für mehr Lebensqualität'],'tiles',[
 ('Willkommen zur siebten Folge von Zukunft der Medizin.','Willkommen zur siebten Folge von „Zukunft der Medizin“.'),
 ('Diese Woche: eine Gentherapie für das Gehirn, eine KI, die Krebs neu ordnet, die Frage nach den gesunden Jahren und Bewegung trotz Querschnittlähmung.',
  'Diese Woche: eine Gentherapie für das Gehirn, eine KI, die Krebs neu ordnet, die Frage nach den gesunden Jahren und Bewegung trotz Querschnittlähmung.')])
# 1 Gentherapie
sl(1,'card','Gentherapie',[],'card',[('','')],sub='Ein fehlendes Gen im Gehirn ersetzen')
sl(1,'split','Phelan-McDermid-Syndrom',['Seltene, erbliche Entwicklungsstörung','Ursache: Veränderungen im Gen SHANK3','Viele Betroffene: zugleich Autismus-Diagnose','MIT, Fachblatt „Nature“ (Dezember 2026)'],'shank3',[
 ('Bei einer seltenen, erblichen Entwicklungsstörung ist ein bestimmtes Gen verändert. Viele Betroffene haben zugleich eine Autismus-Diagnose.',
  'Bei einer seltenen, erblichen Entwicklungsstörung (Phelan-McDermid-Syndrom) ist das Gen SHANK3 verändert. Viele Betroffene haben zugleich eine Autismus-Diagnose.'),
 ('Ein Forschungsteam in den USA hat im Fachblatt Nature eine Gentherapie vorgestellt, die eine intakte Kopie dieses Gens ins Gehirn bringt.',
  'Ein Forschungsteam des MIT hat im Fachblatt „Nature“ eine Gentherapie vorgestellt, die eine intakte Kopie dieses Gens ins Gehirn bringt.')])
sl(1,'split','Ergebnis im Tiermodell',['Zwei Tiermodelle, darunter Weißbüschelaffen','Bewegung, Angstverhalten, Hirnsignale verbessert','Schwierigste Denkaufgaben: kein Effekt','Bis zu 4 Jahre ohne größere Sicherheitsprobleme'],'brainnet',same(
 'Getestet wurde sie an zwei Tiermodellen, darunter kleine Affen. Bewegung, Angstverhalten und die Verbindungen im Gehirn normalisierten sich weitgehend.',
 'Nur bei den schwierigsten Denkaufgaben blieb der Unterschied bestehen. Größere Sicherheitsprobleme traten bis zu vier Jahre lang nicht auf.'))
sl(1,'split','Was bedeutet das?',['Lizenz: Jaguar Gene Therapy','Erste Tests am Menschen seit 2025','Noch keine Ergebnisse am Menschen','Tierdaten nicht einfach übertragbar'],'timeline7',same(
 'Die Therapie ist an ein Unternehmen lizenziert, das sie seit 2025 am Menschen prüft.',
 'Ergebnisse am Menschen gibt es aber noch nicht. Tierversuche lassen sich nicht einfach übertragen.'))
sl(1,'portrait','Kriya Therapeutics',['Research Triangle Park, North Carolina (USA)','KRIYA.288: Gentherapie bei Typ-1-Diabetes','1 Spritze in den Muskel → Enzym Glukokinase','Studie RELIEVE: erste Person behandelt (Dez. 2026)'],'p_kriya',same(
 'Im Porträt: ein Gentherapie-Unternehmen aus dem Osten der USA.',
 'Es hat in diesem Monat den ersten Menschen mit Typ-1-Diabetes behandelt. Eine einzige Spritze in den Muskel soll dort ein Enzym bilden lassen, das Zucker verarbeitet.',
 'So soll der Blutzucker stabiler werden, unabhängig von der Bauchspeicheldrüse. Die Studie prüft zunächst die Sicherheit, eine Heilung ist das nicht.'))
# 2 KI
sl(2,'card','KI gegen Krebs',[],'card',[('','')],sub='Tumoren nach Erbgut statt nach Organ ordnen')
sl(2,'split','Molekulare Nachbarschaften',['Dana-Farber Cancer Institute, Boston','Fachblatt „Cell“ (10.12.2026)','Daten von mehr als 16.000 Patienten','24 Gruppen, nur 4 von einer Krebsart geprägt'],'neigh',same(
 'Ein Krebszentrum in Boston hat im Fachblatt Cell ein KI-Modell vorgestellt, das Tumoren nach ihrem Erbgut ordnet, nicht nach dem Organ.',
 'Bei mehr als 16.000 Patienten fand es 24 molekulare Nachbarschaften. Nur vier davon bestanden überwiegend aus einer einzigen Krebsart.'))
sl(2,'split','Hinweise für die Therapie',['Brustkrebs: Untergruppe sprach besser auf Anti-HER2-Therapie an','CDKN2A-Verlust: kürzere Wirkung von Chemotherapie (explorativ)','Rückblickende Daten, ein Zentrum','Prospektive Prüfung nötig'],'her2',same(
 'Bei Brustkrebs fand das Modell eine Gruppe, die besonders gut auf eine gezielte Therapie gegen HER2 ansprach.',
 'Noch ist es ein Forschungswerkzeug. Bevor es Behandlungen lenkt, muss es in vorausschauenden Studien geprüft werden.'))
sl(2,'portrait','Owkin',['Paris, gegründet 2016','Gründer: ein Arzt und ein KI-Forscher','Föderiertes Lernen: Daten bleiben in der Klinik','MSIntuit: Vorauswahl bei Darmkrebs (MSI)'],'p_owkin',same(
 'Im Porträt: ein KI-Unternehmen aus Paris, gegründet 2016 von einem Arzt und einem KI-Forscher.',
 'Es trainiert Modelle mit Daten aus vielen Kliniken, ohne dass die Daten das Krankenhaus verlassen. Ein Modell sucht auf Gewebeschnitten von Darmkrebs nach einer bestimmten Erbgut-Eigenschaft.'))
# (Absatz „Partner sind große Pharmakonzerne …“ für die Länge ≤ 5 Min. gestrichen)
# 3 Longevity
sl(3,'card','Longevity',[],'card',[('','')],sub='Gesunde Jahre statt Rekordalter')
sl(3,'split','Wie weit lässt sich Leben verlängern?',['Fachblatt „Aging“ (22.12.2026), Team aus Madrid','Lebenserwartung weltweit: ~49 (1950) → 73 Jahre','Japan und Spanien: nahe 85 Jahre','Biologische Grenze: etwa 120–125 Jahre'],'lifeexp',same(
 'Im Fachblatt Aging fragt ein Team aus Madrid, wie weit sich das Leben verlängern lässt. Die Lebenserwartung weltweit stieg von etwa 49 Jahren im Jahr 1950 auf heute 73.',
 'Als biologische Grenze gelten etwa 120 bis 125 Jahre. Wichtiger als ein Rekordalter seien deshalb mehr gesunde Jahre.'))
sl(3,'split','Vorsicht beim Testmarkt',['Gentests, Laborpakete, Wearables, Ganzkörper-Scans','Risiko: unnötige Untersuchungen, Fehlalarme','Meinungsbeitrag, keine neue Studie'],'healthspan',same(
 'Die Autoren sehen einen wachsenden Markt für Langlebigkeits-Tests kritisch, von Gentests bis zu Scans des ganzen Körpers.',
 'Solche Tests können unnötige Untersuchungen und Fehlalarme auslösen. Es ist ein Meinungsbeitrag, keine neue Studie.'))
sl(3,'portrait','Aspen Neuroscience',['San Diego (Kalifornien)','Sasineprocel: eigene Zellen → Dopamin-Vorläuferzellen','ASPIRO: 15 Behandelte, offen, ohne Vergleichsgruppe','Zulassungsstudie: erste Gabe geplant 2. Hälfte 2027'],'p_aspen',same(
 'Im Porträt: ein Biotech-Unternehmen aus San Diego in Kalifornien.',
 'Es verwandelt eigene Körperzellen von Menschen mit Parkinson in Vorläufer von Nervenzellen, die den Botenstoff Dopamin bilden. Diese werden ins Gehirn eingesetzt.',
 'In einer kleinen, offenen Studie mit 15 Behandelten war keine Unterdrückung des Immunsystems nötig. Eine große Zulassungsstudie soll 2027 beginnen.'))
# 4 Lebensqualität
sl(4,'card','Technik für mehr Lebensqualität',[],'card',[('','')],sub='Bewegung trotz Querschnittlähmung')
sl(4,'split','Stimulation am Rückenmark',['Kessler Foundation (USA), Fachblatt PNAS','47 Menschen mit vollständiger motorischer Querschnittlähmung','Implantierter Stimulator über dem Rückenmark'],'spine',same(
 'Bei einer vollständigen Querschnittlähmung können Betroffene die Beine meist nicht mehr bewegen. Ein Team der Kessler-Stiftung in den USA hat 47 von ihnen mit einem Stimulator am Rückenmark untersucht.',
 'Alle 47 konnten damit mindestens ein Gelenk willentlich bewegen. Mehr als 80 Prozent sogar mindestens vier von sechs.'))
sl(4,'split','Was heißt das für den Alltag?',['8 hatten vorher keine messbaren Restverbindungen','Bewegt wurde im Liegen oder halb sitzend','Offen: Gehen, Selbstständigkeit im Alltag'],'joints',same(
 'Acht von ihnen hatten vorher keine messbaren Hinweise auf erhaltene Nervenverbindungen.',
 'Bewegt wurde im Liegen. Ob daraus Gehen oder mehr Selbstständigkeit im Alltag wird, ist noch offen.'))
sl(4,'portrait','ONWARD Medical',['Eindhoven (Niederlande), Forschung in der Schweiz','ARC-EX: Stimulation über die Haut, freigegeben in USA und EU','Ziel: Handfunktion nach unvollständiger Querschnittlähmung','ARC-IM und ARC-BCI: nur in Studien'],'p_onward',same(
 'Im Porträt: ein Medizintechnik-Unternehmen aus Eindhoven in den Niederlanden, mit Forschung in der Schweiz.',
 'Sein Gerät stimuliert das Rückenmark von außen über die Haut. In den USA und Europa ist es für das Training der Hände nach unvollständiger Querschnittlähmung freigegeben.',
 'Ein Implantat, auch in Verbindung mit einem Hirnimplantat, wird bisher nur in Studien geprüft. Für Langzeitergebnisse fehlen noch Daten.'))
sl(0,'outro','Bis nächste Woche',['Alle Quellen und Hintergründe: medizin-aktuell.eu'],'outro',[
 ('Alle Quellen und Hintergründe finden Sie auf medizin-aktuell.eu. Frohe Feiertage und bis nächste Woche.','Alle Quellen und Hintergründe finden Sie auf medizin-aktuell.eu. Frohe Feiertage und bis nächste Woche.')])
