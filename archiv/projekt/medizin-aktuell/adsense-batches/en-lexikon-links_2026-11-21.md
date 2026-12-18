# EN-Lexikon-Links umgestellt – 21.11.2026

Auftrag: Links auf englischen Seiten (/en/) vom DE-Lexikon (/medizin-lexikon/…) auf das EN-Lexikon (/en/medical-encyclopedia/…) umstellen.

## Ergebnis
- Geprüft: 331 EN-Seiten und 143 EN-Beiträge per dry_run (`href="/medizin-lexikon/`). Treffer auf 110 Seiten und 2 Beiträgen.
- **Geändert: 98 Inhalte (96 Seiten, 2 Beiträge), 1022 Links** in 202 Ersetzungen (je Seite meist 2: Brotkrumen-Zeile + „Related terms“-Absatz).
- Zuordnung: `/medizin-lexikon/` → `/en/medical-encyclopedia/` (96×); `/medizin-lexikon/<b>/#<de-slug>` → über `de2en_map.json` → `/en/medical-encyclopedia/<en-b>/#<en-slug>` (alle Ziele im Anker-Verzeichnis vorhanden).
- Anker-Verzeichnis: 26 EN-Buchstabenseiten 5572–5598 gelesen, 18876 `ma-lex-item`-IDs (= Index-Stand Lauf 16); 186 EN-Einzel-Begriffsseiten.
- **Offene Links ohne EN-Ziel: 0.**
- **Bewusst unverändert: 24 Links** „German version …/Deutsche Fassung“ (Sprachverweis auf die DE-Fassung, gewollt) auf 14 EN-Begriffsseiten und 10 EN-Vertiefungen, z. B. 14416 → /medizin-lexikon/b/bauchschmerzen/, 5226 → /medizin-lexikon/aktinische-keratose/. Die 14 EN-Begriffsseiten blieben ganz unverändert (nur dieser Link) und haben, wie die 10 Vertiefungen, weiterhin Treffer bei `href="/medizin-lexikon/`.
- Methode: `wp_replace_in_page`/`wp_replace_in_post`, find = eindeutiges Segment vom ersten bis letzten betroffenen href einer Zeile, replace = gleiches Segment mit neuen href-Werten, `expected_count` 1 (ersetzt den vorherigen dry_run; Eindeutigkeit vorab im geladenen Inhalt geprüft). Linktexte, Status, Datum, Slugs unverändert. Alle 202 Aufrufe occurrences=1, verified=true; Argumente per Transkript-Abgleich byte-genau gegen die Jobdatei geprüft. Keine Fehler, kein Bad Gateway. Undo-Tokens gültig bis ca. 24.11.2026 12:00 UTC.
- Beiträge 4648 und 1658 nicht angefasst (nicht unter den EN-URLs).
- Stichprobe `wp_verify_rendered_page`: 4843 Cold sores (200, .ma-lex-crumb vorhanden), 5167 Skin pigmentation disorders (200), Beitrag 5145 Laser/Vitamin C (200). 4843 dry_run: 0× `href="/medizin-lexikon/`, 1× `/en/medical-encyclopedia/h/#herpes-simplex`.

## Geänderte Inhalte

| ID | Typ | Links | Ersetzungen | URL |
|---|---|---|---|---|
| 4759 | Beitrag | 1 | 1 | /en/ai-in-skin-cancer-detection-what-apps-and-devices-can-do/ |
| 4843 | Seite | 6 | 2 | /en/cold-sores-triggers-treatment-and-transmission/ |
| 4846 | Seite | 7 | 2 | /en/athletes-foot-symptoms-treatment-and-prevention/ |
| 4849 | Seite | 7 | 2 | /en/nail-fungus-recognising-treating-and-preventing-it/ |
| 4855 | Seite | 8 | 2 | /en/sinusitis-symptoms-and-treatment/ |
| 4858 | Seite | 6 | 2 | /en/dry-eyes-causes-and-treatment/ |
| 4861 | Seite | 7 | 2 | /en/flu-influenza-symptoms-vaccination-and-treatment/ |
| 4867 | Seite | 9 | 2 | /en/haemorrhoids-symptoms-grades-and-treatment/ |
| 4870 | Seite | 9 | 2 | /en/cellulite-causes-myths-and-treatments/ |
| 4873 | Seite | 6 | 2 | /en/excessive-sweating-hyperhidrosis-causes-and-treatment/ |
| 4879 | Seite | 8 | 2 | /en/diarrhoea-causes-fluid-replacement-and-warning-signs/ |
| 4882 | Seite | 8 | 2 | /en/cystitis-symptoms-treatment-and-prevention/ |
| 4885 | Seite | 10 | 2 | /en/melasma-causes-prevention-and-treatment/ |
| 4891 | Seite | 10 | 2 | /en/lactose-intolerance-symptoms-test-and-diet/ |
| 4894 | Seite | 10 | 2 | /en/underactive-thyroid-symptoms-and-treatment/ |
| 4897 | Seite | 9 | 2 | /en/common-cold-course-what-helps-and-when-to-see-a-doctor/ |
| 4903 | Seite | 8 | 2 | /en/constipation-causes-help-and-warning-signs/ |
| 4906 | Seite | 7 | 2 | /en/iron-deficiency-causes-symptoms-and-treatment/ |
| 4911 | Seite | 10 | 2 | /en/heartburn-and-reflux-disease-causes-and-help/ |
| 4915 | Seite | 9 | 2 | /en/psoriasis-causes-and-treatment/ |
| 4918 | Seite | 11 | 2 | /en/shingles-herpes-zoster-symptoms-treatment-vaccination/ |
| 4921 | Seite | 10 | 2 | /en/lipoedema-symptoms-differentiation-and-treatment/ |
| 4927 | Seite | 10 | 2 | /en/gout-causes-attacks-and-treatment/ |
| 4930 | Seite | 11 | 2 | /en/collagen-function-in-the-body-and-evidence/ |
| 4934 | Seite | 11 | 2 | /en/irritable-bowel-syndrome-symptoms-diagnosis-and-treatment/ |
| 4937 | Seite | 11 | 2 | /en/bronchial-asthma-symptoms-triggers-and-treatment/ |
| 4943 | Seite | 11 | 2 | /en/rosacea-symptoms-triggers-and-treatment/ |
| 4947 | Seite | 10 | 2 | /en/hashimotos-thyroiditis-symptoms-blood-values-and-treatment/ |
| 4950 | Seite | 10 | 2 | /en/polycystic-ovary-syndrome-pcos-signs-and-treatment/ |
| 4953 | Seite | 11 | 2 | /en/hyaluronic-acid-in-the-body-in-skincare-and-as-a-filler/ |
| 4959 | Seite | 11 | 2 | /en/varicose-veins-causes-risks-and-treatment/ |
| 4963 | Seite | 11 | 2 | /en/hair-loss-types-causes-and-treatment/ |
| 4966 | Seite | 11 | 2 | /en/sleep-disorders-insomnia-causes-and-help/ |
| 4970 | Seite | 11 | 2 | /en/tinnitus-causes-assessment-and-treatment/ |
| 4975 | Seite | 11 | 2 | /en/botulinum-toxin-effect-uses-and-risks/ |
| 4979 | Seite | 11 | 2 | /en/atrial-fibrillation-symptoms-stroke-risk-and-treatment/ |
| 4982 | Seite | 11 | 2 | /en/hay-fever-symptoms-pollen-seasons-and-treatment/ |
| 4986 | Seite | 10 | 2 | /en/endometriosis-symptoms-diagnosis-and-treatment/ |
| 4991 | Seite | 9 | 2 | /en/type-2-diabetes-causes-symptoms-and-treatment/ |
| 4995 | Seite | 10 | 2 | /en/vitamin-d-function-deficiency-and-requirements/ |
| 4998 | Seite | 11 | 2 | /en/atopic-eczema-causes-flare-ups-and-treatment/ |
| 5002 | Seite | 11 | 2 | /en/high-blood-pressure-hypertension-values-consequences-treatment/ |
| 5006 | Seite | 11 | 2 | /en/heart-failure-causes-and-treatment/ |
| 5011 | Seite | 11 | 2 | /en/fatty-liver-causes-consequences-and-what-helps/ |
| 5014 | Seite | 10 | 2 | /en/acne-causes-types-and-treatment/ |
| 5018 | Seite | 10 | 2 | /en/menopause-symptoms-hormones-and-treatment/ |
| 5021 | Seite | 11 | 2 | /en/osteoporosis-risk-diagnosis-and-treatment/ |
| 5027 | Seite | 11 | 2 | /en/erectile-dysfunction-causes-and-treatment/ |
| 5031 | Seite | 11 | 2 | /en/depression-signs-causes-and-help/ |
| 5034 | Seite | 11 | 2 | /en/back-pain-causes-warning-signs-and-what-helps/ |
| 5037 | Seite | 11 | 2 | /en/osteoarthritis-causes-symptoms-and-treatment/ |
| 5047 | Seite | 10 | 2 | /en/eyelid-surgery-blepharoplasty-upper-and-lower-lids/ |
| 5054 | Seite | 10 | 2 | /en/dental-implants-procedure-durability-and-risks/ |
| 5058 | Seite | 12 | 2 | /en/copd-symptoms-diagnosis-and-treatment/ |
| 5063 | Seite | 9 | 2 | /en/liposuction-procedure-limits-and-risks/ |
| 5071 | Seite | 12 | 2 | /en/diabetes-mellitus-types-symptoms-and-treatment/ |
| 5075 | Seite | 10 | 2 | /en/migraine-symptoms-triggers-and-treatment/ |
| 5078 | Seite | 10 | 2 | /en/periodontitis-causes-signs-and-treatment/ |
| 5082 | Seite | 12 | 2 | /en/dementia-types-signs-and-treatment/ |
| 5087 | Seite | 12 | 2 | /en/kidney-stones-colic-treatment-and-prevention/ |
| 5091 | Seite | 12 | 2 | /en/coeliac-disease-symptoms-diagnosis-and-gluten-free-diet/ |
| 5094 | Seite | 12 | 2 | /en/parkinsons-disease-symptoms-diagnosis-and-treatment/ |
| 5099 | Seite | 12 | 2 | /en/slipped-disc-symptoms-warning-signs-and-treatment/ |
| 5141 | Seite | 10 | 2 | /en/breast-augmentation-methods-risks-and-aftercare/ |
| 5145 | Beitrag | 13 | 9 | /en/laser-treatment-for-pigmentation-preparation-aftercare-and-what-a-30-vitamin-c-serum-really-does/ |
| 5147 | Seite | 12 | 2 | /en/anxiety-disorders-types-causes-and-treatment/ |
| 5151 | Seite | 12 | 2 | /en/stroke-warning-signs-acute-treatment-and-prevention/ |
| 5155 | Seite | 12 | 2 | /en/skin-cancer-types-early-detection-and-sun-protection/ |
| 5159 | Seite | 12 | 2 | /en/heart-attack-signs-first-aid-and-treatment/ |
| 5163 | Seite | 11 | 2 | /en/facelift-techniques-healing-and-risks/ |
| 5167 | Seite | 17 | 2 | /en/skin-pigmentation-disorders-types-laser-and-care/ |
| 5170 | Seite | 11 | 2 | /en/lip-fillers-procedure-risks-and-limits/ |
| 5173 | Seite | 11 | 2 | /en/nose-reshaping-rhinoplasty-procedure-and-risks/ |
| 5179 | Seite | 11 | 2 | /en/hives-urticaria-causes-and-treatment/ |
| 5183 | Seite | 11 | 2 | /en/wrinkle-treatment-with-fillers-effect-and-risks/ |
| 5186 | Seite | 13 | 2 | /en/vitiligo-causes-and-treatment/ |
| 5189 | Seite | 11 | 2 | /en/tooth-whitening-bleaching-methods-and-risks/ |
| 5193 | Seite | 14 | 2 | /en/tooth-decay-caries-development-treatment-and-prevention/ |
| 5199 | Seite | 11 | 2 | /en/veneers-types-procedure-durability-and-risks/ |
| 5203 | Seite | 14 | 2 | /en/root-canal-treatment-procedure-success-rates-and-costs/ |
| 5206 | Seite | 11 | 2 | /en/tummy-tuck-abdominoplasty-procedure-healing-and-risks/ |
| 5210 | Seite | 11 | 2 | /en/breast-reduction-reasons-procedure-risks-and-insurance/ |
| 5213 | Seite | 11 | 2 | /en/thread-lift-effect-durability-and-risks/ |
| 5217 | Seite | 11 | 2 | /en/microneedling-effect-procedure-risks-and-limits/ |
| 5223 | Seite | 11 | 2 | /en/warts-causes-types-and-treatment/ |
| 5226 | Seite | 11 | 2 | /en/actinic-keratosis-recognising-treating-preventing/ |
| 5230 | Seite | 11 | 2 | /en/bad-breath-halitosis-causes-and-what-helps/ |
| 5233 | Seite | 11 | 2 | /en/aligners-invisible-braces-procedure-and-limits/ |
| 5236 | Seite | 11 | 2 | /en/wisdom-teeth-when-to-remove-them-procedure-and-risks/ |
| 5243 | Seite | 11 | 2 | /en/gum-recession-causes-consequences-and-treatment/ |
| 5247 | Seite | 11 | 2 | /en/breast-lift-mastopexy-procedure-scars-and-risks/ |
| 5251 | Seite | 11 | 2 | /en/chemical-peel-depths-procedure-and-risks/ |
| 5259 | Seite | 11 | 2 | /en/basal-cell-carcinoma-recognition-and-treatment/ |
| 5267 | Seite | 10 | 2 | /en/ear-correction-otoplasty-procedure-and-risks/ |
| 5271 | Seite | 11 | 2 | /en/cryolipolysis-fat-freezing-effect-and-risks/ |
| 5275 | Seite | 11 | 2 | /en/moles-harmless-or-suspicious-checks-and-removal/ |
| 5279 | Seite | 11 | 2 | /en/teeth-grinding-bruxism-causes-and-treatment/ |
| 5283 | Seite | 11 | 2 | /en/contact-dermatitis-causes-allergy-testing-and-treatment/ |

## Hinweis für künftige Läufe
- Der Generator der EN-Vertiefungen/EN-Begriffsseiten setzt offenbar DE-Lexikonlinks. Neue EN-Seiten sollten direkt `/en/medical-encyclopedia/…` verwenden (Map `de2en_map.json`: DE-Slug → [EN-Buchstabe, EN-Slug]).
