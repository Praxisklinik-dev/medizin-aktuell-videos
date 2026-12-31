"""Deutschen Sprechtext für die Stimmkopie aufbereiten: Zahlen ausschreiben, Abkürzungen auflösen, Aussprache-Lexikon."""
import re
from num2words import num2words

LEX = {  # Schreibung -> Aussprache (Lautschrift, die das Modell richtig spricht)
    # Folge 8 Zukunft der Medizin (31.12.2026)
    "CT-Bildern": "Ze-Te-Bildern", "Mayo Clinic": "Mejo Klinik", "Fachblatt Aging": "Fachblatt Ejdsching", "Aarhus": "Orhus", "Austin": "Ostin", "Cambridge": "Kejmbridsch", "Michigan": "Mischigen", "Hirnimplantat": "Hirn-Implantat", "Bauchspeicheldrüsenkrebs": "Bauchspeicheldrüsen-Krebs", "Fernmetastasen": "Fern-Metastasen", "Notschalter": "Not-Schalter", "Gewebeschnitte": "Gewebe-Schnitte", "Abwehrsignale": "Abwehr-Signale", "Umbruchphasen": "Umbruch-Phasen", "Gefäßzellen": "Gefäß-Zellen", "Neurotechnik": "Neuro-Technik", "Überproduktion": "Über-Produktion",
    # Mythos-Check Konterbier/Kater (30.12.2026)
    "Konterbier": "Konter-Bier", "Alkoholspiegel": "Alkohol-Spiegel", "Katermittel": "Kater-Mittel", "Flüssigkeitsmangel": "Flüssigkeits-Mangel", "Neujahrsmorgen": "Neujahrs-Morgen",
    # Mythos-Check Kortison-Creme (30.12.2026)
    "Hautverdünnung": "Haut-Verdünnung", "Entzugsreaktionen": "Entzugs-Reaktionen", "Fingerspitze": "Finger-Spitze", "Handflächen": "Hand-Flächen",
    # Mythos-Check Sitzen/Rauchen (30.12.2026)
    "Sterberisiko": "Sterbe-Risiko", "Rauchstopp": "Rauch-Stopp", "Todesfälle": "Todes-Fälle", "Bewegungsmesser": "Bewegungs-Messer", "Schreibtisch": "Schreib-Tisch",
    # Wochenrückblick KW 52 (30.12.2026)
    "Zuzahlungen": "Zu-Zahlungen", "Belastungsgrenze": "Belastungs-Grenze", "Blutdruckmittel": "Blutdruck-Mittel", "Blutdruckwert": "Blutdruck-Wert", "Aldosteron": "Aldo-steron", "Zelltherapie": "Zell-Therapie", "Multiple Myelom": "Multiple Mü-elom", "Atemwegsinfekt": "Atemwegs-Infekt", "Krankenversicherung": "Kranken-Versicherung", "Blutkrebs": "Blut-Krebs", "Scheinmedikament": "Schein-Medikament",
    # Longevity-Dossier NMN/NR (26.12.2026)
    "NMN": "En-Em-En", "NR": "En-Er", "NAD-Spiegel": "En-A-De-Spiegel", "Laborwert": "Labor-Wert", "Jungbrunnen": "Jung-Brunnen", "Nahrungsergänzung": "Nahrungs-Ergänzung", "Parkinson-Patienten": "Parkinson-Patienten",
    # Mythos-Check Detox (26.12.2026)
    "Detox-Diäten": "Detox-Diäten", "Saftkur": "Saft-Kur", "Kohlendioxid": "Kohlen-Dioxid", "Mineralstoffe": "Mineral-Stoffe", "Abführmittel": "Abführ-Mittel",
    # Mythos-Check Akne/Hygiene (25.12.2026)
    "Haarfollikel": "Haar-Follikel", "Talgdrüse": "Talg-Drüse", "Hautflora": "Haut-Flora", "Hautarztpraxis": "Hautarzt-Praxis", "Mitesser": "Mit-Esser",
    # Folge 7 Zukunft der Medizin (24.12.2026)
    "HER2": "Her-zwei", "Querschnittlähmung": "Querschnitt-Lähmung", "Eindhoven": "Eind-hofen", "Forschungswerkzeug": "Forschungs-Werkzeug",
    # Wochenrückblick-Lehren KW 47–51 (20.12.2026)
    "Body-Mass-Index": "Bodi-Mass-Index", "Notfallreform": "Notfall-Reform", "Zuckergetränke": "Zucker-Getränke", "Energydrinks": "Enerdschi-Drinks", "Arzneimittelreform": "Arzneimittel-Reform", "Nachbehandlung": "Nach-Behandlung", "Rückfallrisiko": "Rückfall-Risiko", "Süßstoff": "Süß-Stoff", "Pflegereform": "Pflege-Reform", "Pflegekassen": "Pflege-Kassen", "Atemwegsinfekte": "Atemwegs-Infekte", "Lymphom-Form": "Lümfom-Form", "Pflegebegleitung": "Pflege-Begleitung", "Arzneimittelbehörde": "Arzneimittel-Behörde", "Grippefälle": "Grippe-Fälle",
    "Grippewelle": "Grippe-Welle", "Sättigungshormon": "Sättigungs-Hormon", "Zulassungsstudie": "Zulassungs-Studie", "Ebola-Fälle": "Ebola-Fälle",
    # Longevity-Dossier Sinclair (15.12.2026)
    "Sinclair": "Sinkler", "Resveratrol": "Res-vera-trol", "Steuergene": "Steuer-Gene", "Lesezeichen": "Lese-Zeichen", "Zellversuchen": "Zell-Versuchen", "Hauptursache": "Haupt-Ursache",
    "Handchirurgie": "Hand-Chirurgie", "Lp(a)HORIZON": "El-Pe-A-Horizon", "Lp(a)": "El-Pe-A", "vs.": "gegenüber", "Lipoprotein(a)": "Lipoprotein A", "LDL": "El-De-El", "HDL": "Ha-De-El",
    "KI": "Ka-I", "Hautkrebs": "Haut-Krebs", "HIV": "Ha-I-Vau", "Abnehmspritze": "Abnehm-Spritze", "EU": "E-U", "EMA": "E-M-A", "FDA": "F-D-A", "WHO": "W-H-O", "RKI": "R-K-I", "CRISPR": "Krisper", "ECDC": "E-Ze-De-Ze", "Bundibugyo": "Bundi-Bugjo",
    "Karpaltunnelsyndrom": "Karpal-Tunnel-Syndrom", "Kortisonspritze": "Kortison-Spritze", "Pelacarsen": "Pelazarsen", "Olpasiran": "Olpasiran", "Retatrutid": "Reta-trutid", "Semaglutid": "Sema-glutid",
    "mg/dL": "Milligramm pro Deziliter", "mmol/L": "Millimol pro Liter", "nmol/L": "Nanomol pro Liter",
    "medizin-aktuell.eu": "medizin aktuell punkt e u", "z. B.": "zum Beispiel", "bzw.": "beziehungsweise", "ca.": "zirka",
    "Dr.": "Doktor", "Prof.": "Professor", "u. a.": "unter anderem", "d. h.": "das heißt", "NEJM": "New England Journal of Medicine",
    "Ezetimib": "Ezeti-mib", "Rosuvastatin": "Rosuva-statin", "Plaque": "Plack",
    # Folge 2 Zukunft der Medizin (21.11.2026)
    "USA": "U-S-A", "US-": "U-S-", "ALS": "A-L-S", "Angioödem": "Angio-ödem", "Bradykinin": "Brady-kinin",
    "Locked-in-Syndrom": "Lockt-inn-Sündrom", "Seoul": "Se-ul", "Seattle": "Siättl", "Smartphone": "Smartfon",
    "Lymphdrüsenkrebs": "Lümf-drüsenkrebs", "Mammographien": "Mammografien",
    # Neuauflage Nr. 34 Medizin 2031 (29.11.2026)
    "Patientenakte": "Patienten-Akte", "Ersteinschätzung": "Erst-Einschätzung", "Bewegungsmangel": "Bewegungs-Mangel", "vorformulieren": "vor-formulieren",
    # Neuauflage Nr. 49 Ärzte ohne Grenzen (03.12.2026)
    "Darfur": "Dar-fur", "Dnipro": "Dni-pro", "Masernfälle": "Masern-Fälle", "Kühlkette": "Kühl-Kette", "Gesundheitseinrichtungen": "Gesundheits-Einrichtungen", "Südsudan": "Süd-Sudan", "Cholera": "Kolera", "Gesundheitswesen": "Gesundheits-Wesen",
    # Neuauflage Nr. 50 Augenlaser & Steinlaser (03.12.2026)
    "Augenlasern": "Augen-Lasern", "Kamerabildern": "Kamera-Bildern", "Nierenstein": "Nieren-Stein", "Steinart": "Stein-Art",
    # Neuauflage Nr. 51 Augenlasern & Truthahn (03.12.2026)
    "IBM": "I-B-M", "LASIK": "Lasik", "Thanksgiving": "Sänks-giving", "Truthahnknorpel": "Truthahn-Knorpel", "Femtosekundenlaser": "Femto-Sekunden-Laser", "SMILE": "Smail", "Laborunfall": "Labor-Unfall", "Gewebelinse": "Gewebe-Linse", "Laserlicht": "Laser-Licht",
    # Neuauflage Nr. 2 Laser-Geschichte (21.11.2026)
    "Maiman": "Mei-män", "Maser": "Meiser",
    # Neuauflage Nr. 3 EKG mit KI (21.11.2026)
    # Neuauflage Nr. 4 Medizin 2041 (21.11.2026)
    "Schweineniere": "Schweine-Niere", "Genschere": "Gen-Schere",
    # Neuauflage Nr. 5 Heimgeräte (21.11.2026)
    "Praxislaser": "Praxis-Laser", "Energiedichte": "Energie-Dichte", "Hautkontakt-Sensor": "Haut-Kontakt-Sensor", "IPL": "I-Pe-El",
    # Neu Nr. 66 Hautpflege vor/nach Laser (06.12.2026)
    "CO2-Laser": "Ce-O-zwei-Laser", "duftstofffreie": "duftstoff-freie", "Selbstbräuner": "Selbst-Bräuner", "Haarentfernung": "Haar-Entfernung", "Klinik-Merkblatt": "Klinik-Merkblatt",
    # Neuauflage Nr. 6 Spinat und Eisen (22.11.2026)
    "Oxalsäure": "Oxal-säure", "Polyphenole": "Poly-phenole", "Vitamin C": "Vitamin Zeh", "Kommafehler": "Komma-Fehler",
    # Neuauflage Nr. 7 KI-Medikamente (22.11.2026)
    "AlphaFold": "Alpha-Fold", "Placebo": "Plazebo", "Lungenfibrose": "Lungen-Fibrose",
    # Neuauflage Nr. 8 Antibiotika und Erkältung (22.11.2026)
    "Cochrane": "Kockrän",
    # Neuauflage Nr. 10 KI in der Pathologie (23.11.2026)
    "Gigabyte": "Giga-beit", "Krebsbefunde": "Krebs-Befunde", "Biopsien": "Bi-opsien", "Grundlagenmodelle": "Grundlagen-Modelle", "Schnittbilder": "Schnitt-Bilder",
    # Neuauflage Nr. 13 Fingerknacken (23.11.2026)
    "Gelenkflüssigkeit": "Gelenk-Flüssigkeit", "Gelenkflächen": "Gelenk-Flächen", "Langzeitstudien": "Langzeit-Studien", "Hohlraum": "Hohl-Raum",
    "EKG": "E-Ka-Ge", "Smartwatches": "Smart-wotsches", "Smartwatch": "Smart-wotsch", "die 112": "die eins eins zwei", "Vorhofflimmern": "Vorhof-flimmern",
    # Neuauflage Nr. 15 Pigmentflecken lasern (24.11.2026)
    "Dermatoskop": "Dermato-skop", "Lichtschutzfaktor": "Licht-schutz-faktor", "Pigmentflecken": "Pigment-Flecken", "Altersfleck": "Alters-Fleck", "weglasern": "weg-lasern", "Vitamin-C-": "Vitamin-Zeh-",
    # Neuauflage Nr. 16 Kortison in Hautcremes (24.11.2026)
    "Hautcremes": "Haut-Cremes", "Hautcreme": "Haut-Creme", "kortisonfreie": "kortison-freie", "Dehnungsstreifen": "Dehnungs-Streifen", "Online-Shops": "Onlein-Schops", "verschreibungspflichtigen": "verschreibungs-pflichtigen", "Stichprobe": "Stich-Probe",
    # Neuauflage Nr. 17 Daumenbruch (24.11.2026)
    "Bennett": "Bännett", "Daumensattelgelenk": "Daumen-Sattel-Gelenk", "Bruchstücken": "Bruch-Stücken", "Bruchstücke": "Bruch-Stücke", "Gelenkfläche": "Gelenk-Fläche", "Gelenkbrüchen": "Gelenk-Brüchen", "Gelenkbrüche": "Gelenk-Brüche", "Röntgenbild": "Röntgen-Bild", "ein CT": "ein Zeh-Teh", "Winterstein-Bruch": "Winterstein-Bruch",
    # Neuauflage Nr. 19 Zell-Verjüngung am Auge (25.11.2026)
    "Yamanaka-Faktoren": "Jamanaka-Faktoren", "Epigenom": "Epi-Genom", "Sehnerven": "Seh-Nerven", "Sehnerv": "Seh-Nerv", "Sehnerv-Infarkt": "Seh-Nerv-Infarkt", "Gesichtsfeld": "Gesichts-Feld", "Kontrollgruppe": "Kontroll-Gruppe", "Augenpraxis": "Augen-Praxis",
    # Neuauflage Nr. 20 selektive Photothermolyse (25.11.2026)
    "Photothermolyse": "Foto-Thermo-Lyse", "Wellenlänge": "Wellen-Länge", "Blutgefäß": "Blut-Gefäß", "Blutfarbstoff": "Blut-Farbstoff", "Tattoofarbe": "Tättu-Farbe", "Tattoos": "Tättus", "Lichtpuls": "Licht-Puls", "Gefäßlaser": "Gefäß-Laser", "Laser-Haarentfernung": "Laser-Haar-Entfernung", "Pigmentstörungen": "Pigment-Störungen", "Laserbehandlung": "Laser-Behandlung", "Tätowierfarbe": "Tätowier-Farbe", "Haarentfernung": "Haar-Entfernung",
    # Neuauflage Nr. 21 Grapefruit und Tabletten (25.11.2026)
    "Pomelo": "Pomelo", "Bitterorange": "Bitter-Orange", "Cholesterinsenker": "Cholesterin-Senker", "Wirkstoffe": "Wirk-Stoffe", "Wirkstoff": "Wirk-Stoff", "Mindestmenge": "Mindest-Menge", "Muskelschäden": "Muskel-Schäden", "Nierenversagen": "Nieren-Versagen", "Wechselwirkung": "Wechsel-Wirkung",
    # Neuauflage Nr. 23 Hyaluronsäure zum Trinken (26.11.2026)
    "Hyaluronsäure": "Hüalu-ron-säure", "Hautfeuchtigkeit": "Haut-Feuchtigkeit", "Hauttypen": "Haut-Typen", "Basispflege": "Basis-Pflege", "Sonnenschutz": "Sonnen-Schutz", "Unterarm": "Unter-Arm",
    # Neuauflage Nr. 25 OP-Roboter (26.11.2026)
    "OP-Robotern": "O-Pe-Robotern", "OP-Videos": "O-Pe-Videos", "Roboter-OP": "Roboter-O-Pe", "Gallenblasen": "Gallen-Blasen", "Gallenblase": "Gallen-Blase", "Forschungsroboter": "Forschungs-Roboter", "Baltimore": "Baltimor", "in 3D": "in drei-D", "Einzelschritte": "Einzel-Schritte",
    # Neuauflage Nr. 26 ChatGPT und Symptome (27.11.2026)
    "ChatGPT": "Tschätt-Dschi-Pi-Ti", "OpenAI": "Open-Ei-Ei", "Chatbots": "Tschätt-Bots", "Chatbot": "Tschätt-Bot", "Oxford-Studie": "Oxford-Studie", "Arztbrief": "Arzt-Brief", "Arztgespräch": "Arzt-Gespräch", "Arzttermin": "Arzt-Termin", "Lähmungen": "Lähmungen",
    # Neuauflage Nr. 27 Baby KJ / Gen-Schere (27.11.2026)
    "Baby KJ": "Bäibi Ka-Jot", "KJ": "Ka-Jot", "Philadelphia": "Filadelfia", "Neugeborenen-Screening": "Neugeborenen-Skrining", "Zielsequenz": "Ziel-Sequenz", "Leitlinienentwurf": "Leitlinien-Entwurf", "Stoffwechselstörung": "Stoffwechsel-Störung", "Langzeitdaten": "Langzeit-Daten",
    # Neuauflage Nr. 28 KI am Laser (27.11.2026)
    "CE-Kennzeichnung": "Ze-E-Kennzeichnung", "Hautfotos": "Haut-Fotos", "Medizinprodukten": "Medizin-Produkten", "Medizinprodukt": "Medizin-Produkt", "Hochrisiko": "Hoch-Risiko", "Gesundheitsdaten": "Gesundheits-Daten", "Strahlenschutz": "Strahlen-Schutz", "Laser-Einstellung": "Laser-Einstellung",
    # Neuauflage Nr. 29 Faustschlag-Wunde (27.11.2026)
    "Boxhiebverletzung": "Boxhieb-Verletzung", "Fingergrundgelenk": "Finger-Grundgelenk", "Fingerendglied": "Finger-Endglied", "Gelenkinfektion": "Gelenk-Infektion", "Strecksehnen": "Streck-Sehnen", "Strecksehne": "Streck-Sehne",
    # Neuauflage Nr. 30 Krafttraining 90 Minuten (28.11.2026)
    "Krafttraining": "Kraft-Training", "Sterberisiko": "Sterbe-Risiko", "Beobachtungsstudie": "Beobachtungs-Studie", "Vorerkrankungen": "Vor-Erkrankungen",
    # Neuauflage Nr. 31 Älter werden ohne Abbau (28.11.2026)
    "Yale-Universität": "Jeil-Universität", "Gehgeschwindigkeit": "Geh-Geschwindigkeit", "Ausgangswerten": "Ausgangs-Werten", "Älterwerden": "Älter-werden",
    # Neuauflage Nr. 32 Retatrutid bei Kniearthrose (28.11.2026)
    "Kniearthrose": "Knie-Arthrose", "Bewegungstherapie": "Bewegungs-Therapie",
    # Neuauflage Nr. 35 Hunde-Langlebigkeit (29.11.2026)
    "Tierarztpraxen": "Tierarzt-Praxen", "Tierarztpraxis": "Tierarzt-Praxis", "Alterskrankheiten": "Alters-Krankheiten", "Lebensraum": "Lebens-Raum", "Prüfteilen": "Prüf-Teilen", "Zahnpflege": "Zahn-Pflege",
    # Neuauflage Nr. 36 Filler-Notfall (29.11.2026)
    "Gefäßverschluss": "Gefäß-Verschluss", "Schönheitsbehandlungen": "Schönheits-Behandlungen", "Augenlicht": "Augen-Licht", "Zornesfalte": "Zornes-Falte", "Augenschmerzen": "Augen-Schmerzen", "Füllstoffe": "Füll-Stoffe", "Notfallplan": "Notfall-Plan",
    # Neuauflage Nr. 38 KI im Mammographie-Screening (30.11.2026)
    "Screening": "Skrining", "Brustkrebs": "Brust-Krebs", "Mammographie": "Mammografie", "Fehlalarme": "Fehl-Alarme", "Lesearbeit": "Lese-Arbeit", "Krebsfälle": "Krebs-Fälle", "Auswertung": "Aus-Wertung",
    # Neuauflage Nr. 39 Medizin 2051 (30.11.2026)
    "Erwerbsalter": "Erwerbs-Alter", "Pflegebedarf": "Pflege-Bedarf", "Hausärztin": "Haus-Ärztin", "Lebensjahre": "Lebens-Jahre",
    # Neuauflage Nr. 40 Fleck weglasern / KI (30.11.2026)
    "Hautkrebsfälle": "Hautkrebs-Fälle", "Hautkrebs": "Haut-Krebs", "Pigmentfleck": "Pigment-Fleck", "Kosmetikstudio": "Kosmetik-Studio", "Krebszellen": "Krebs-Zellen", "Praxisalltag": "Praxis-Alltag", "Bildtests": "Bild-Tests", "Frühform": "Früh-Form",
    # Neuauflage Nr. 41 Senolytika / Zombiezellen (01.12.2026)
    "Zombiezellen": "Zombie-Zellen", "Entzündungssignale": "Entzündungs-Signale", "Biomarker": "Bio-Marker", "Nahrungsergänzungsmitteln": "Nahrungs-Ergänzungs-Mitteln", "Selbstversuche": "Selbst-Versuche", "Knochenabbau": "Knochen-Abbau", "Knochenbildung": "Knochen-Bildung",
    # Neuauflage Nr. 48 EKG mit KI (02.12.2026)
    "Herzultraschall": "Herz-Ultraschall", "Pumpfunktion": "Pump-Funktion",
    # Neuauflage Nr. 45 Laser und Krebs (02.12.2026)
    # Neuauflage Nr. 52 KI-Notizen (03.12.2026)
    "Los Angeles": "Loss Ändschelis", "Burnout-Werte": "Börn-aut-Werte", "Burnout": "Börn-aut", "Sprachmodell": "Sprach-Modell", "Patientenkontakten": "Patienten-Kontakten",
    "UV-Licht": "U-Vau-Licht", "Fallserie": "Fall-Serie", "krebserregend": "krebs-erregend", "Röntgenstrahlen": "Röntgen-Strahlen", "Laserlicht": "Laser-Licht", "Hautlaser": "Haut-Laser", "Infrarotlicht": "Infrarot-Licht",
    "Wärmesäulen": "Wärme-Säulen", "Oberhaut": "Ober-Haut", "lichtgeschädigter": "licht-geschädigter", "Hautschicht": "Haut-Schicht",
    # Neuauflage Nr. 53 Gen-Editierung gegen Cholesterin (04.12.2026)
    "DNA-Baustein": "De-En-A-Baustein", "DNA": "De-En-A", "Basen-Editor": "Basen-Editor", "Gen-Editierung": "Gen-Editierung", "Infusionsreaktionen": "Infusions-Reaktionen", "Kontrollgruppe": "Kontroll-Gruppe", "Cholesterinsenker": "Cholesterin-Senker",
    # Neuauflage Nr. 54 KI bei der Darmspiegelung (04.12.2026)
    # Neuauflage Nr. 58 KI prüft die Netzhaut (05.12.2026)
    "Hausarztpraxis": "Hausarzt-Praxis", "Zulassungsstudien": "Zulassungs-Studien", "behandlungsbedürftigen": "behandlungs-bedürftigen", "Diabetes-Schäden": "Diabetes-Schäden",
    "Krebsvorstufe": "Krebs-Vorstufe", "Krebsvorsorgen": "Krebs-Vorsorgen", "Beobachtungsstudie": "Beobachtungs-Studie", "Trefferquote": "Treffer-Quote",
    # Neuauflage Nr. 57 ChatGPT als Arzt (05.12.2026)
    "chatten": "tschätten", "Geburtsdatum": "Geburts-Datum",
    # Neuauflage Nr. 61 KI hört beim Arzt mit (06.12.2026)
    "Gesprächsaufnahmen": "Gesprächs-Aufnahmen", "Schreibarbeit": "Schreib-Arbeit", "Sprach-KI": "Sprach-Ka-I",
    # Neuauflage Nr. 59 KI am Laser – was kann sie wirklich? (05.12.2026)
    # Neuauflage Nr. 63 Rotes Fleisch und Diabetes / Neu5Gc (06.12.2026)
    "Neu5Gc": "Neu-fünf-Ge-Ze", "Typ-2-Diabetes": "Typ-zwei-Diabetes", "Lammfleisch": "Lamm-Fleisch", "Rindfleisch": "Rind-Fleisch", "Insulinresistenz": "Insulin-Resistenz", "Hülsenfrüchte": "Hülsen-Früchte", "Säugetiere": "Säuge-Tiere",
    "Hautärzte": "Haut-Ärzte", "Lasereinstellungen": "Laser-Einstellungen", "Pulsdauer": "Puls-Dauer", "Laser-Roboter": "Laser-Roboter", "KI-Laser": "Ka-I-Laser",
    # Mythos Sonnencreme im Winter (19.12.2026)
    "UV-A-Strahlung": "U-Vau-A-Strahlung", "UV-Index": "U-Vau-Index", "UV-Strahlung": "U-Vau-Strahlung", "UV-Schutz": "U-Vau-Schutz", "Höhenmeter": "Höhen-Meter", "Lichtschutzfaktor": "Licht-Schutz-Faktor", "Sonnencreme": "Sonnen-Creme", "Sonnenbrille": "Sonnen-Brille",
}

def year(m):
    return num2words(int(m.group(0)), lang="de", to="year")


def num(m):
    s = m.group(0).replace(".", "").replace(",", ".")
    try:
        if "." in s:
            a, b = s.split(".")
            return num2words(int(a), lang="de") + " Komma " + " ".join(num2words(int(c), lang="de") for c in b)
        return num2words(int(s), lang="de")
    except Exception:
        return m.group(0)


MONATE = "Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember"


def datum(m):  # "am 22. November" -> "am zweiundzwanzigsten November" (Dativ nach am/vom/bis zum)
    return m.group(1) + num2words(int(m.group(2)), lang="de", to="ordinal") + "n " + m.group(3)


def prep(t):
    for k in sorted(LEX, key=len, reverse=True):
        t = t.replace(k, LEX[k])
    t = re.sub(r"\b((?:am|vom|zum|Am|Vom) )(\d{1,2})\. (" + MONATE + r")", datum, t)
    t = re.sub(r"(\d)\s*%", r"\1 Prozent", t)
    t = re.sub(r"(\d)\s*×", r"\1 mal", t)
    t = re.sub(r"(?<![\d.,])1[1-9]\d\d(?![\d.,]\d)", year, t)  # Jahreszahlen 1100–1999: neunzehnhundert…
    t = re.sub(r"\b(\d{1,3}(?:\.\d{3})+|\d+(?:,\d+)?)\b", num, t)
    t = t.replace(" – ", ", ").replace("–", " bis ").replace("„", "").replace("“", "")
    return re.sub(r"\s+", " ", t).strip()


if __name__ == "__main__":
    import sys
    print(prep(" ".join(sys.argv[1:])))
