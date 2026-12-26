import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de", "ld_name", "ld_about", "ld_alt1", "ld_alt2"]
KEYS = list(segs) + EXTRA

def strip_code(s): return re.sub(r'<style.*?</style>|<script.*?</script>', '', s, flags=re.S)
def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = strip_code(s)
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self): super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t: self.err.append(f"mismatch </{t}> {self.stack[-3:]}")
        else: self.stack.pop()

tpl_tags = tags(tpl)
en_nums = nums(en)
en_txt = strip_code(en)
NAMES = ["MCV", "B12", "Onkopedia", "DGHO", "NHS", "112"]
FIXED = ["s69", "s71", "s74"]
REFMAP = {"s7": "kasten_h", "s34": "warn_h", "s40": "faq_h", "s53": "rel_h", "s65": "cta_lead", "s67": "cta_btn", "s68": "sources_h"}
Q = ("s13", "s15", "s41", "s43", "s45", "s47", "s49", "s51")
DOT = ("s4", "s6", "s8", "s9", "s10", "s11", "s12", "s14", "s27", "s31", "s33", "s39", "s42", "s44", "s46", "s48", "s50", "s52", "s75")
COLON = ("s5", "s18", "s65")
NODOT = ("s1", "s2", "s3", "s7", "s16", "s17", "s19", "s20", "s21", "s22", "s23", "s24", "s25", "s26", "s28", "s29", "s30", "s32", "s34", "s35", "s36", "s37", "s38",
         "s40", "s53", "s54", "s55", "s56", "s57", "s58", "s59", "s60", "s61", "s62", "s63", "s64", "s66", "s67", "s68", "s69", "s71", "s73", "s74")
EN_URLS = re.findall(r'href="([^"]+)"', en)
IN_EN_TPL = tpl.count("[[in_en]]")

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = load(lang)
    T = dict(m.T)
    R = ref[lang]
    probs = []
    missing = [k for k in KEYS if k not in T]
    extra = [k for k in T if k not in KEYS]
    if missing: probs.append(f"missing keys {missing}")
    if extra: probs.append(f"extra keys {extra}")
    out = tpl.replace("[[title]]", m.TITLE).replace("[[lang]]", lang).replace("[[url_ferritin]]", R["url_ferritin"]).replace("[[url_eisenmangel]]", R["url_eisenmangel"])
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if out.count("<script") != 1 or "javascript:" in out.lower(): probs.append("script")
    try: json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', out, re.S).group(1))
    except Exception as e: probs.append(f"json-ld invalid {e}")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    en_n = Counter(en_nums)
    if lang == "nb": en_n["113"] += 1
    if ln != en_n: probs.append(f"nums differ: extra {ln - en_n} missing {en_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = list(EN_URLS)
    exp.remove("/en/medical-encyclopedia/a/")
    exp[exp.index("/en/medical-encyclopedia/i/iron-deficiency/")] = R["url_eisenmangel"]   # inline link in Common causes
    exp[exp.index("/?p=15412")] = R["url_eisenmangel"]
    i = exp.index("/?p=6937"); exp[i:i+1] = ["https://medizin-aktuell.eu/en/medical-encyclopedia/a/anaemia/", "https://medizin-aktuell.eu/medizin-lexikon/a/anamie/"]
    exp[exp.index("/en/medical-encyclopedia/f/ferritin/")] = R["url_ferritin"]
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    out_txt = strip_code(out)
    for cls in ["ma-kasten", "ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz",
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<table", "<tr>", "<th>", "<td>"] + NAMES:
        if out_txt.count(cls) != en_txt.count(cls) and not (lang == "nb" and cls == "112"): probs.append(f"count {cls}: {out_txt.count(cls)} vs {en_txt.count(cls)}")
    if out_txt.count("<li>") != en_txt.count("<li>") + 1: probs.append(f"count <li>: {out_txt.count('<li>')} vs {en_txt.count('<li>') + 1}")
    gdl = len(re.findall(r'g/dl', out_txt, re.I)); gl = len(re.findall(r'g/l(?![a-z])', out_txt, re.I))
    if gdl != 11: probs.append(f"g/dl count {gdl} != 11")
    if gl != 8: probs.append(f"g/l count {gl} != 8")
    who = len(re.findall(r'(?<![A-Za-zÀ-ž])(WHO|OMS|DSÖ)(?![a-z])', out_txt))
    if not 3 <= who <= 6: probs.append(f"WHO/OMS/DSÖ count {who} (EN 3 abbreviations + 3 full names)")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    for k in FIXED: chk = chk.replace(segs[k], "")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)",
                "Frequently asked", "Key points", "At a glance", "Related terms", "Sources</h2>", "Test your knowledge", "Medical Quiz",
                "Medical Encyclopedia", "German version", "English version", "Deutsche Fassung", "Last updated", "accessed", "Blood &amp; Laboratory", "iron stores", "Iron deficiency",
                "iron deficiency", "Anaemia", "anaemia", "Haemoglobin", "haemoglobin", "Full blood count", "full blood count", "Sickle cell", "Haemolysis", "haemolysis", "Aplastic",
                "When to see a doctor", "Call 112", "Dr. med.", " & ", "EU emergency number", "Onkopedia guideline", "Germany)", "Common causes", "Finding the cause",
                "tiredness", "pallor", "World Health Organization", "non-pregnant", "Pregnant women", "red blood cells"]:
        if bad in chk and not (lang == "fr" and bad in ("Sources</h2>", " ;", " .")):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 40 or "<" in m.TITLE: probs.append("TITLE must be the short term name")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k, rk in REFMAP.items():
        if T.get(k) != R[rk]: probs.append(f"{k} must be ref {rk!r}: {R[rk]!r}")
    for k in ("crumb", "in_en", "version_en", "version_de"):
        if T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
    for k in Q:
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in DOT:
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in COLON:
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in ("s70", "s72"):
        if not (T.get(k, "").startswith("(") and T.get(k, "").endswith(")")): probs.append(f"{k} must be in parentheses ( … )")
        if "2026" not in T.get(k, ""): probs.append(f"{k} needs 2026")
    if "NHS" not in T.get("s72", ""): probs.append("s72 needs NHS")
    if not T.get("s31", "").startswith(","): probs.append("s31 must start with ','")
    if "2026" not in T.get("s75", ""): probs.append("s75 needs 2026")
    if "Onkopedia" not in T.get("s73", "") or "DGHO" not in T.get("s73", ""): probs.append("s73 needs Onkopedia + DGHO")
    if "112" not in T.get("s39", ""): probs.append("s39 needs 112")
    if T.get("ld_about") != m.TITLE: probs.append("ld_about must equal TITLE")
    if T.get("s3") != m.TITLE: probs.append("s3 must equal TITLE")
    if "MCV" not in T.get("s33", "") or "MCV" not in T.get("s50", ""): probs.append("s33/s50 need MCV")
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
