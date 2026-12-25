import re
HERE = __file__.rsplit('/', 1)[0]
en = open(f"{HERE}/en.html", encoding="utf-8").read()
out = en

def rep(old, key, count=1):
    global out
    n = out.count(old)
    assert n == count, (key, n, old[:70])
    out = out.replace(old, f"[[{key}]]")

def para(start, key):
    m = re.search(r'<p>(' + re.escape(start) + r'.*?)</p>', out)
    assert m, key
    rep(m.group(1), key)

# lead + in short
rep(re.search(r'<p><strong>(Hardly any concept.*?)</strong></p>', out).group(1), "lead")
rep("In short:", "short_b")
rep(re.search(r'<p><strong>\[\[short_b\]\]</strong> (.*?)</p>', out).group(1), "short_p")

rep("What are senescent cells?", "h2_1")
para("Cells that are too badly damaged", "p1a")
old = ('<p>The state itself, <a href="/en/medical-encyclopedia/s/#senescence">senescence</a>, is not harmful in principle: it prevents damaged cells from turning malignant and plays a role in wound healing. It apparently only becomes a problem when such cells pile up permanently and burden the surrounding tissue with inflammatory signals. <a href="/en/medical-encyclopedia/s/#senolytics">Senolytics</a> are meant to reduce this burden selectively – usually in short, repeated bursts of treatment rather than as continuous therapy.</p>')
assert out.count(old) == 1
out = out.replace(old, '<p>[[p1b_pre]] <a href="/en/medical-encyclopedia/s/#senescence">[[link_senescence]]</a> [[in_en]] [[p1b_mid]] <a href="/en/medical-encyclopedia/s/#senolytics">[[link_senolytics]]</a> [[in_en]] [[p1b_post]]</p>')

rep("The evidence in humans", "h2_2")
old = ('<li><strong>Dasatinib plus quercetin (D+Q), bone:</strong> in a randomised phase 2 trial at the Mayo Clinic with 60 women after the <a href="/en/menopause-symptoms-hormones-and-treatment/">menopause</a>, D+Q missed the primary endpoint (bone loss). However, bone formation increased – particularly in women with many senescent cells, who also showed higher bone density at the wrist.</li>')
assert out.count(old) == 1
out = out.replace(old, '<li><strong>[[l1_b]]</strong> [[l1_pre]] <a href="/en/menopause-symptoms-hormones-and-treatment/">[[link_menopause]]</a> [[in_en]] [[l1_post]]</li>')
rep("D+Q, Alzheimer's disease:", "l2_b")
rep(" a small phase 1 trial with five patients showed feasibility and safety but no change in amyloid and tau biomarkers.", "l2")
rep("Fisetin:", "l3_b")
rep(" a trial in COVID-19 was stopped for lack of efficacy; no benefit has been demonstrated so far.", "l3")
rep("UBX0101 (knee osteoarthritis):", "l4_b")
rep(" the programme by the company Unity Biotechnology did not meet its phase 2 goals.", "l4")
out = out.replace("<strong>[[l2_b]]</strong>[[l2]]", "<strong>[[l2_b]]</strong> [[l2]]")
out = out.replace("<strong>[[l3_b]]</strong>[[l3]]", "<strong>[[l3_b]]</strong> [[l3]]")
out = out.replace("<strong>[[l4_b]]</strong>[[l4]]", "<strong>[[l4_b]]</strong> [[l4]]")
para("The bone trial ran for 20 weeks", "p2")

rep("The bone trial in detail", "h2_3")
old = ('<p>The Mayo trial was published in <em>Nature Medicine</em> in 2024 and is registered as NCT04313634. It was randomised but open-label: participants knew whether they were receiving D+Q. The main goal was the change in the bone resorption marker CTx after 20 weeks. It fell by 4.1 per cent on D+Q and by 7.7 per cent in the control group – no meaningful difference. The bone formation marker P1NP, by contrast, rose by around 16 per cent more than in the control group after two and four weeks; after 20 weeks this lead was no longer detectable. In an analysis explicitly described as exploratory, the main beneficiaries were the third of women with the highest burden of senescent cells: in them, P1NP rose more clearly, bone resorption fell in the short term, and <a href="/en/medical-encyclopedia/b/bone-density-scan-dxa/">bone density</a> at the forearm was 2.7 per cent higher after 20 weeks. No serious adverse events occurred.</p>')
assert out.count(old) == 1
out = out.replace(old, '<p>[[p3_pre]] <em>Nature Medicine</em> [[p3_mid]] <a href="/en/medical-encyclopedia/b/bone-density-scan-dxa/">[[link_dxa]]</a> [[in_en]] [[p3_post]]</p>')

rep("Why a cancer drug of all things?", "h2_4"); para("Dasatinib is a tyrosine kinase inhibitor", "p4")
rep("New approaches", "h2_5"); para("Research is increasingly relying", "p5")
rep("Limitations of the studies so far", "h2_6"); para("The human studies are small and short", "p6")
rep("What does this mean for patients?", "h2_7"); para("In practical terms, senolytics", "p7")
rep("Conclusion", "h2_8"); para("The Mayo researchers sum it up", "p8")
rep("What happens next?", "h2_9"); para("The Mayo Clinic considers larger", "p9")

rep("Frequently asked questions", "faq_h")
faq = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', out)
assert len(faq) == 4
for i, (q, a) in enumerate(faq, 1):
    rep(q, f"q{i}")
    if i < 4:
        rep(a, f"a{i}")
old = 'Senolytics are meant to remove aged cells, whereas rapamycin slows a central growth signalling pathway in the cell. Both are being studied in ageing research, and neither is approved for this purpose. More in our comparison <a href="/en/senolytics-or-rapamycin/">Senolytics or rapamycin</a>.'
assert out.count(old) == 1
out = out.replace(old, '[[a4_pre]] <a href="/en/senolytics-or-rapamycin/">[[link_comparison]]</a> [[in_en]].')

rep("How reliable is the study?", "ev_h")
rep("Moderate reliability", "ev_badge")
rep("<b>Studied in</b> humans (60 healthy postmenopausal women; plus smaller studies, e.g. 5 people with Alzheimer's)", "<b>[[ev1_b]]</b> [[ev1]]")
rep("<b>Study type</b> randomised, controlled, open-label (phase 2)", "<b>[[ev2_b]]</b> [[ev2]]")
rep("<b>Duration</b> 20 weeks", "<b>[[ev3_b]]</b> [[ev3]]")
rep("<b>Funding</b> US National Institutes of Health (NIH)", "<b>[[ev4_b]]</b> [[ev4]]")
out = out.replace("[[<b>[[ev1_b]]</b> [[ev1]]]]", "<b>[[ev1_b]]</b> [[ev1]]").replace("[[<b>[[ev2_b]]</b> [[ev2]]]]", "<b>[[ev2_b]]</b> [[ev2]]").replace("[[<b>[[ev3_b]]</b> [[ev3]]]]", "<b>[[ev3_b]]</b> [[ev3]]").replace("[[<b>[[ev4_b]]</b> [[ev4]]]]", "<b>[[ev4_b]]</b> [[ev4]]")
rep("Primary endpoint missed; the benefit in women with many senescent cells comes from a subgroup and needs confirmation.", "ev_note")

rep("Note: This article is for general information only and does not replace medical advice. Dasatinib is a prescription-only cancer drug with relevant side effects. Last updated: December 2026.", "disclaimer")

rep("Play short", "short_play")
rep("The video is only loaded from YouTube (Google) when you click. Details in the privacy policy.", "short_note")
out = out.replace('title="Removing “zombie cells”?"', 'title="[[short_title]]"')
rep("The key points in one minute – our short on YouTube (Voice: AI replica of Dr. Görkem Atalay, authorised).", "short_caption")

old = '<p class="ma-hub-link"><strong>More on this topic:</strong> <a href="/en/longevity-overview/">Longevity in 2026 – what research really shows</a></p>'
assert out.count(old) == 1
out = out.replace(old, '<p class="ma-hub-link"><strong>[[hub_b]]</strong> <a href="/en/longevity-overview/">[[hub_link]]</a> [[in_en]]</p>\n<p>[[versions_pre]] <a href="https://medizin-aktuell.eu/en/removing-zombie-cells-where-senolytics-research-stands-in-2026/">[[versions_en]]</a> [[versions_mid]] <a href="https://medizin-aktuell.eu/zombiezellen-entfernen-wo-die-senolytika-forschung-2026-steht/">[[versions_de]]</a>.</p>')
rep("<h3>Sources</h3>", "<h3>[[sources_h]]</h3>")
out = out.replace("[[<h3>[[sources_h]]</h3>]]", "<h3>[[sources_h]]</h3>")
rep("Mayo Clinic: Drugs that kill 'zombie cells' may benefit some older women, but not all (Nature Medicine, 2024)", "src1")
rep("Lifespan.io: Results of a Phase 1 Trial of Senolytics for Alzheimer's (2025)", "src2")
rep("Longevity Next: The Senolytics Pipeline in 2026 (updated 21.09.2026)", "src3")
rep("Mayo Clinic: Reimagining osteoporosis – How senolytics are opening a new frontier in bone health (05.08.2026)", "src4")
rep("Farr JN et al. Effects of intermittent senolytic therapy on bone metabolism in postmenopausal women: a phase 2 randomized controlled trial. Nat Med 2024;30:2605-12,", "src5")

open(f"{HERE}/template.html", "w", encoding="utf-8").write(out)
keys = re.findall(r'\[\[(\w+)\]\]', out)
print(len(set(keys)), sorted(set(keys), key=keys.index))
# text left untranslated outside placeholders/tags?
txt = re.sub(r'<[^>]+>', ' ', re.sub(r'srcdoc="[^"]*"', '', out))
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{4,}', txt))
