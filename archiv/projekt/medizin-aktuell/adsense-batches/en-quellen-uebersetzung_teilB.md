# EN-Quellen-Übersetzung – Teil B (IDs < 17000)

Lauf: 22./23.11.2026 (geplanter Lauf, Auftrag Dr. G. Atalay vom 23.11.2026)
Zuständigkeit: nur EN-Seiten/-Beiträge mit ID < 17000 (IDs ≥ 17000 = Teil A, nicht angefasst).

## Vorgehen
- Kandidaten per wp_search („(German)“, „Deutsche Gesellschaft“, „Bundesministerium“, „abgerufen“, „Patienteninformation“, „gesundheitsinformation.de“, „Leitlinie“), nur /en/-URLs mit ID < 17000.
- Änderung nur per wp_replace_in_page / wp_replace_in_post (expected_count 1), immer nur der deutschsprachige Textteil. Ersetzt wurden ausschließlich Passagen OHNE href bzw. nur der Linktext zwischen `>` und `</a>` – kein href verändert, kein Link entfernt, keine Quelle gelöscht oder zusammengeführt.
- Regel: englische Beschreibung zuerst, Originaltitel in „…“, Kennzeichnung „(in German)“; Abkürzungen (DGVS, DGGG, AWMF, G-BA, BfArM …) beibehalten; „u. a.“ → „et al.“, „AWMF-Register“ → „AWMF register“, „Stand 2019, in Überarbeitung“ → „version 2019, under revision“.
- Standardzeilen vereinheitlicht:
  - „IQWiG: gesundheitsinformation.de – Gesundheitsinformationen des Instituts …“ → „IQWiG (German Institute for Quality and Efficiency in Health Care): gesundheitsinformation.de – health information („…“) (in German)“
  - „Bundesministerium für Gesundheit: gesund.bund.de – Nationales Gesundheitsportal“ → „German Federal Ministry of Health: gesund.bund.de – National Health Portal („Nationales Gesundheitsportal“) (in German)“
- Danach wp_verify_rendered_page: alle 36 geänderten Seiten HTTP 200 (erster Parallel-Durchlauf lief in Loopback-Timeouts, Wiederholung in kleinen Gruppen: alle 200).

## Geänderte Seiten (36) – übersetzte Zeilen / <a href= vorher → nachher

| ID | URL (/en/…) | Zeilen | Links vorher/nachher |
|---|---|---|---|
| 4947 | hashimotos-thyroiditis-symptoms-blood-values-and-treatment | 4 | 16/16 |
| 4927 | gout-causes-attacks-and-treatment | 3 | 16/16 |
| 5006 | heart-failure-causes-and-treatment | 4 | 17/17 |
| 4979 | atrial-fibrillation-symptoms-stroke-risk-and-treatment | 5 | 18/18 |
| 4894 | underactive-thyroid-symptoms-and-treatment | 3 | 16/16 |
| 4995 | vitamin-d-function-deficiency-and-requirements | 1 | 17/17 |
| 5155 | skin-cancer-types-early-detection-and-sun-protection | 4 | 23/23 |
| 5151 | stroke-warning-signs-acute-treatment-and-prevention | 3 | 20/20 |
| 5141 | breast-augmentation-methods-risks-and-aftercare | 3 | 17/17 |
| 5031 | depression-signs-causes-and-help | 4 | 18/18 |
| 4911 | heartburn-and-reflux-disease-causes-and-help | 1 | 16/16 |
| 5021 | osteoporosis-risk-diagnosis-and-treatment | 3 | 24/24 |
| 4937 | bronchial-asthma-symptoms-triggers-and-treatment | 2 | 23/23 |
| 4950 | polycystic-ovary-syndrome-pcos-signs-and-treatment | 3 | 17/17 |
| 4963 | hair-loss-types-causes-and-treatment | 3 | 17/17 |
| 4970 | tinnitus-causes-assessment-and-treatment | 3 | 20/20 |
| 4986 | endometriosis-symptoms-diagnosis-and-treatment | 2 | 17/17 |
| 5011 | fatty-liver-causes-consequences-and-what-helps | 2 | 17/17 |
| 5018 | menopause-symptoms-hormones-and-treatment | 2 | 16/16 |
| 5027 | erectile-dysfunction-causes-and-treatment | 3 | 18/18 |
| 5034 | back-pain-causes-warning-signs-and-what-helps | 2 | 18/18 |
| 5147 | anxiety-disorders-types-causes-and-treatment | 3 | 19/19 |
| 5087 | kidney-stones-colic-treatment-and-prevention | 2 | 23/23 |
| 5099 | slipped-disc-symptoms-warning-signs-and-treatment | 4 | 19/19 |
| 5078 | periodontitis-causes-signs-and-treatment | 3 | 16/16 |
| 5193 | tooth-decay-caries-development-treatment-and-prevention | 5 | 17/17 |
| 5179 | hives-urticaria-causes-and-treatment | 3 | 14/14 |
| 5223 | warts-causes-types-and-treatment | 3 | 11/11 |
| 4879 | diarrhoea-causes-fluid-replacement-and-warning-signs | 2 | 14/14 |
| 4858 | dry-eyes-causes-and-treatment | 2 | 11/11 |
| 5283 | contact-dermatitis-causes-allergy-testing-and-treatment | 4 | 14/14 |
| 5199 | veneers-types-procedure-durability-and-risks | 3 | 14/14 |
| 5189 | tooth-whitening-bleaching-methods-and-risks | 3 | 14/14 |
| 4801 | health-data-as-raw-material-for-ai-… (Beitrag, nur Linktexte) | 5 | 6/6 |
| 4782 | asking-chatgpt-and-co-about-your-health-… (Beitrag, Linktext) | 1 | 9/9 |
| 4769 | ai-in-colonoscopy-more-polyps-found-… (Beitrag, 1 Linktext + 1 Zeile) | 2 | 8/8 |

**Summe: 36 Seiten, 105 übersetzte Zeilen. Keine Quelle entfernt, kein href geändert.**

Geprüft ohne Änderungsbedarf: 5091 (Coeliac disease) – bereits sauber.

Hinweis: Link-Zahlen manuell aus dem gelesenen Inhalt gezählt; alle Ersetzungen enthielten keinen href, daher Anzahl unverändert (Tool-Verifikation „verified: true“ je Ersetzung).

## Offen (nächster Lauf)
- Laser-Medizin (EN): 12205, 12201, 12193, 12189, 12185, 12177, 12157, 12149 – überwiegend schon englisch mit „(German)“, auf deutsche Restformulierungen prüfen.
- Laser & AI-Beiträge: 12294, 12279, 12273.
- 12216 Treatment companion (256 KB, nur gezielt per Suche bearbeiten).
- Beiträge: 5109 (Migraine and Diet), 4757 (AI in Ophthalmology), 15215 (Myth check: cold weather).
- EN-Lexikon (/en/medical-encyclopedia/): 16691, 14566, 14392, 12477, 12462, 12461, 10957, 10931, 8611, 8607, 7063, 7030, 7047, 6939 und weitere.
- Weitere EN-Themenseiten 4650–5300 / 5800–14000, die in diesem Lauf nicht in den Suchtreffern auftauchten (z. B. COPD, Parkinson, Diabetes, Migräne-, Akne-, Rosazea-Gegenstücke) – vermutlich gleiche Standardzeilen IQWiG/BMG; per wp_search „Gesundheitsinformationen des Instituts“ bzw. „Nationales Gesundheitsportal“ gezielt finden.
- 10876 (Due date calculator), 9773 (Contact): nur „(German)“-Kennzeichnung, kein deutscher Text – kein Handlungsbedarf erkannt.

## Fehler
- Keine Schreibfehler. Nur temporäre Loopback-Timeouts bei paralleler Render-Prüfung; Wiederholung erfolgreich (alle 200).
