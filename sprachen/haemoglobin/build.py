import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de", "ld_name", "ld_about", "ld_alt2"]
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
NAMES = ["HbA1c", "B12", "DGHO", "Rili-BÄK", "MedlinePlus", "Onkopedia", "112", "g/dl", "mmol/l", "U.S. National Library of Medicine"]
FIXED = ["s71", "s73"]
REFMAP = {"s37": "warn_h", "s43": "faq_h", "s54": "rel_h", "s65": "cta_lead", "s67": "cta_btn", "s70": "sources_h"}
Q = ("s13", "s15", "s44", "s46", "s48", "s50", "s52")
DOT = ("s4", "s6", "s8", "s9", "s10", "s11", "s12", "s14", "s34", "s36", "s42", "s45", "s47", "s49", "s51", "s53", "s77")
COLON = ("s5", "s18", "s65", "s68")
PAREN_OPEN = ("s32",)
PAREN = ("s72", "s74")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + PAREN_OPEN + PAREN)
IN_EN_TPL = tpl.count("[[in_en]]")
EN_FRAG = ["anaemia", "Anaemia", "haemoglobin", "Haemoglobin", "iron deficiency", "Iron deficiency", "full blood count", "Full blood count", "Haematocrit", "Erythrocytes",
           "Haemolysis", "haemolysis", "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia",
           "Deutsche Fassung", "English version", "German version", "Last updated", "accessed", "Blood &amp; Laboratory", "Key points", "When to see a doctor",
           "Call 112", "EU emergency number", "World Health Organization", "Also of interest", "Germany", "German Medical Association", "in German", "in English",
           "(English)", "(German)", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "pallor", "tiredness", "dehydration", "smoking", "Low:", "High:", "Pregnant", "Women", "Men<", "per cent", "percent", "red pigment", "blood count",
           "bone marrow", "kidney disease", "blood loss", "folate", "folic acid", "guideline", "Guideline on", "quality assurance", "is that normal"]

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
    base = tpl.replace("[[title]]", m.TITLE).replace("[[lang]]", lang).replace("[[url_ferritin]]", R["url_ferritin"]).replace("[[url_eisenmangel]]", R["url_eisenmangel"]).replace("[[url_anaemie]]", R["url_anaemie"])
    out = base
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
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    out_txt = strip_code(out)
    for cls in ["ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz", "ma-term-meta", "ma-kasten", "ma-hub-link",
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p", "<table", "<tr", "<td", "<th"] + NAMES:
        if out_txt.count(cls) != en_txt.count(cls) and not (lang == "nb" and cls == "112"): probs.append(f"count {cls}: {out_txt.count(cls)} vs {en_txt.count(cls)}")
    gl = out_txt.count("g/L") + out_txt.count("g/l"); gle = en_txt.count("g/L") + en_txt.count("g/l")
    if gl != gle: probs.append(f"count g/l: {gl} vs {gle}")
    if out_txt.count("<a ") != en_txt.count("<a "): probs.append(f"count <a : {out_txt.count('<a ')} vs {en_txt.count('<a ')}")
    if out_txt.count("<li>") != en_txt.count("<li>") + 1: probs.append(f"count <li>: {out_txt.count('<li>')} vs {en_txt.count('<li>') + 1}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    for k in FIXED: chk = chk.replace(segs[k], "")
    chk = chk.replace("U.S. National Library of Medicine", "USNLM")
    for bad in EN_FRAG:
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
    for k in PAREN_OPEN:
        if not T.get(k, "").endswith("("): probs.append(f"{k} must end with '('")
    for k in PAREN:
        if not (T.get(k, "").startswith("(") and T.get(k, "").endswith(")")): probs.append(f"{k} must be in parentheses ( … )")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    if not T.get("s30", "").startswith("."): probs.append("s30 must start with '.' (directly after the link)")
    if not T.get("s32", "").startswith(","): probs.append("s32 must start with ',' (directly after the link)")
    for k in ("s72", "s74", "s77"):
        if "2026" not in T.get(k, ""): probs.append(f"{k} needs 2026")
    if "2024" not in T.get("s71", ""): probs.append("s71 needs 2024")
    if "112" not in T.get("s42", ""): probs.append("s42 needs 112")
    if "DGHO" not in T.get("s75", ""): probs.append("s75 needs DGHO")
    if "Rili-BÄK" not in T.get("s76", ""): probs.append("s76 needs Rili-BÄK")
    if T.get("ld_about") != m.TITLE: probs.append("ld_about must equal TITLE")
    if T.get("s3") != m.TITLE: probs.append("s3 must equal TITLE")
    if T.get("s29", "").lower() != T.get("s62", "").lower(): probs.append("s29 and s62 (anaemia) should be the same word")
    if T.get("s31", "").lower() != T.get("s63", "").lower(): probs.append("s31 and s63 (iron deficiency) should be the same words")
    if T.get("s17", "").lower() != T.get("s61", "").lower(): probs.append("s17 and s61 (full blood count) should be the same words")
    if not T.get("s4", "").startswith("(Hb)"): probs.append("s4 must start with '(Hb)'")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    for k in ("s22", "s24", "s26"):
        if T.get(k) != segs[k]: probs.append(f"{k} must stay exactly '{segs[k]}'")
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
