import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("'", "’")
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "sirna_title", "sma_title", "invivo_title"]
URLKEYS = ["url_sirna", "url_sma", "url_invivo"]
KEYS = list(segs) + EXTRA

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f]*\d|\d', s))

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self): super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t: self.err.append(f"mismatch </{t}> {self.stack[-3:]}")
        else: self.stack.pop()

tpl_tags = tags(tpl)
NAMES = ["AMT-130", "RG6496", "RG6662", "GENERATION HD1", "GENERATION HD2", "Enroll-HD", "POINT-HD", "cUHDRS", "TFC", "NfL", "FDA", "MHRA",
         "Roche", "CAG", "HDBuzz", "uniQure N.V.", "Form 8-K", "BLA", "NeurologyLive", "Genentech", "International Huntington Association",
         "Huntington’s Disease Association", "Harding R", "Third Quarter 2026 Financial Results and Business Update",
         "GENERATION HD2 Trial of Tominersen Amended to Include Only Higher Dose", "Letter to the global patient community",
         "Roche ends two Huntington’s disease drug programmes after disappointing results", "Roche/Genentech discontinuing trials", "striatum"]
NAMES_CI = ["tominerse", "huntingtin", "huntington", "placebo"]
NAMES_ALT = {"RNA": ["RNA", "ARN"]}
FIXED = ["s46", "s48", "s50", "s52", "s54", "s56"]
REQ = {"s2": ["AMT-130", "FDA", "Roche", "9", "2026", "1", "2027"],
       "s4": ["CAG"],
       "s12": ["RNA|ARN"], "s13": ["RNA|ARN"],
       "s15": ["striatum"],
       "s16": ["100 mg"],
       "s18": ["I/II", "26", "13", "51", "Enroll-HD"],
       "s19": ["GENERATION HD1", "III", "791", "2021", "GENERATION HD2", "II", "301", "25–50"],
       "s21": ["36", "15", "80", "cUHDRS", "0,005", "48", "12", "44", "61", "TFC", "0,008"],
       "s22": ["NfL", "cUHDRS", "TFC", "16"],
       "s24": ["FDA", "1", "2027", "MHRA", "200"],
       "s25": ["9", "2026"],
       "s30": ["2026", "RG6496", "RG6662", "GENERATION HD2", "Roche"],
       "s31": ["AMT-130", "FDA", "200", "TFC", "36", "2026"],
       "s34": ["GENERATION HD2", "NfL", "16"],
       "s36": ["2026", "FDA", "1", "2027"],
       "s40": ["AMT-130", "RG6662", "CAG", "Huntington’s Disease Association"],
       "s45": ["Harding R", "Roche ends two Huntington’s disease drug programmes after disappointing results", "HDBuzz", "9", "2026"],
       "s47": ["Roche", "GENERATION HD2 / POINT-HD", "Letter to the global patient community", "9", "2026", "PDF"],
       "s49": ["International Huntington Association", "Roche/Genentech discontinuing trials", "9", "2026"],
       "s51": ["uniQure N.V.", "BLA", "AMT-130", "2", "2026", "Form 8-K"],
       "s53": ["uniQure N.V.", "Third Quarter 2026 Financial Results and Business Update", "4", "2026", "Form 8-K"],
       "s55": ["NeurologyLive", "GENERATION HD2 Trial of Tominersen Amended to Include Only Higher Dose", "24", "2025"]}
REFMAP = {"s1": "inshort", "s32": "faq_h", "s41": "more_h", "s44": "sources_h"}
Q = ("s29", "s33", "s35", "s37", "s39")
DOT = ("s2", "s6", "s30", "s31", "s34", "s36", "s38", "s40", "s43", "s45", "s47", "s49", "s51", "s53", "s55")
COLON = ("s1",)
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s7", "s8", "s9", "s10", "s11", "s14", "s17", "s20", "s23", "s26", "s32", "s41", "s44")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", "Europe", "patients", "participants", "Administration", "placebo"), "da": ("Status", "Result", "Europe"), "nb": ("Status", "Result", "Europe"), "sv": ("Status", "Result", "Europe"),
         "es": ("lumbar", "Result", "Europe"), "it": (), "fi": (), "tr": ()}
EN_FRAG = ["In short", "Huntington’s disease", "nerve cells", "antisense drug", "gene therapy", "clinical benefit", "viral vector", "spinal fluid",
           "the brain", "Feature", "How it works", "Administration", "Trials", "Result", "Status", "Risks and open", "What does this mean",
           "Frequently asked", "Why was", "already approved", "What is the difference", "Can I take part", "Related pages", "General information",
           "Last updated", "Sources", "medical encyclopedia", "patients", "participants", "months", "approval", "Europe", "priority review",
           "sham surgery", "open-label", "lumbar", "manageable", "manufacturer", "registry", "accelerated", "Press release", "Medicines Agency",
           "regulator", "treatment", " the ", " and ", " with ", " of the ", "[[", "]]", "  ", " .", " ,", " ;", "..", "Medizinisch geprüft",
           "ärztlich verantwortet", "German version", "in German", "(German)", "(English)", "in English", "Germany", "Deutschland", "(UK)", "999", "116 117",
           "once", "Once"]

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

ok_all = True
meta = {}
en_nums = nums(en)
en_nh = re.sub(r'href="[^"]*"', '', en)
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = load(lang)
    T = dict(m.T)
    R = ref[lang]
    probs = []
    missing = [k for k in KEYS if k not in T]
    extra = [k for k in T if k not in KEYS]
    if missing: probs.append(f"missing keys {missing}")
    if extra: probs.append(f"extra keys {extra}")
    base = tpl
    for uk in URLKEYS: base = base.replace(f"[[{uk}]]", R[uk])
    out = base
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if re.search(r'<script', out, re.I) or "javascript:" in out.lower(): probs.append("script")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    exp_n = Counter(en_nums)
    if ln != exp_n: probs.append(f"nums differ: extra {ln - exp_n} missing {exp_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-faq", "ma-faq-h", "wp-block-table",
                "<details>", "<summary>", "<h2>", "<h3>", "<strong>", "<em>", "<section", "<ul>", "<li>", "<a ", "<table>", "<tr>", "<td", "<th>", "<thead>", "<tbody>", "<figure"]:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    out_nh = re.sub(r'href="[^"]*"', '', out)
    out_cmp = out_nh
    en_cmp = en_nh
    for k in EXTRA: out_cmp = out_cmp.replace(R[k], "")
    for s in ["siRNA or antisense oligonucleotide? RNA medicines compared", "Gene therapy or splicing modifier? Three routes in spinal muscular atrophy", "In vivo or ex vivo gene therapy?"]:
        en_cmp = en_cmp.replace(s, "")
    for nm in NAMES:
        if out_cmp.count(nm) != en_cmp.count(nm): probs.append(f"count {nm}: {out_cmp.count(nm)} vs {en_cmp.count(nm)}")
    out_ci = out_cmp.lower().replace("plasebo", "placebo").replace("lumelää", "placebo").replace("huntingtiin", "huntingtin")
    for nm in NAMES_CI:
        if out_ci.count(nm) != en_cmp.lower().count(nm): probs.append(f"count {nm} (ci): {out_ci.count(nm)} vs {en_cmp.lower().count(nm)}")
    for nm, alts in NAMES_ALT.items():
        c = sum(len(re.findall(r'\b' + a + r'\b', out_cmp)) for a in alts); e = len(re.findall(r'\b' + nm + r'\b', en_cmp))
        if c != e: probs.append(f"count {nm}/{alts}: {c} vs {e}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|h3|em|b|div|span|table|thead|tbody|tr|td|th|figure)[^>]*>', '', chk)
    for k in FIXED: chk = chk.replace(segs[k], "§")
    for k, reqs in REQ.items():
        for r in reqs:
            if not any(alt in T.get(k, "").replace("\u202f", " ").replace("\u00a0", " ") for alt in r.split("|")): probs.append(f"{k} must contain {r!r}")
    for r in sorted({a for rs in REQ.values() for r in rs for a in r.split("|")}, key=len, reverse=True): chk = chk.replace(r, "§")
    for nm in sorted(NAMES, key=len, reverse=True): chk = chk.replace(nm, "§")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if m.TITLE != R["title"]: probs.append(f"TITLE must be ref title: {R['title']!r}")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if "'" in v: probs.append(f"straight apostrophe ' in {k} (use ’)")
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k, rk in REFMAP.items():
        if T.get(k) != R[rk]: probs.append(f"{k} must be ref {rk!r}: {R[rk]!r}")
    for k in EXTRA:
        if T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
    if T.get("s43") != R["note_start"] + " " + R["note_end"]: probs.append(f"s43 must be exactly {R['note_start'] + ' ' + R['note_end']!r}")
    for k in Q:
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in DOT:
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in COLON:
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if not T.get("s36", "").startswith(("No", "Nei", "Nej", "Ei", "Hayır", "Non")): probs.append("s36 must start with the word for 'No'")
    path = f"{HERE}/{lang}.html"
    open(path, "w", encoding="utf-8").write(out)
    sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
    meta[lang] = dict(title=m.TITLE, seo_title=m.SEO_TITLE, seo_desc=m.SEO_DESC, focus=m.FOCUS, slug=m.SLUG, sha=sha, path=path, bytes=len(out.encode("utf-8")))
    status = "OK" if not probs else "PROBLEM " + "; ".join(probs)
    ok_all &= not probs
    print(f"{lang}: {status}  bytes={len(out.encode('utf-8'))} title={len(m.SEO_TITLE)} desc={len(m.SEO_DESC)}")
if not sys.argv[1:]:
    json.dump(meta, open(f"{HERE}/meta.json", "w"), ensure_ascii=False, indent=1)
print("ALL OK" if ok_all else "FIX NEEDED")
