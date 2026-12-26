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
EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/h/haemochromatosis/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/h/hamochromatose/"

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
NAMES = ["HFE", "C282Y", "EASL", "NHS", "112", "gesundheit.gv.at", "Journal of Hepatology"]
FIXED = ["s77", "s79"]
REFMAP = {"s48": "warn_h", "s55": "faq_h", "s64": "rel_h", "s73": "cta_lead", "s75": "cta_btn", "s76": "sources_h"}
Q = ("s56", "s58", "s60", "s62")
DOT = ("s4", "s6", "s22", "s24", "s26", "s32", "s38", "s42", "s44", "s45", "s46", "s47", "s54", "s57", "s59", "s61", "s63", "s83")
COLON = ("s73",)
PAREN_OPEN = ("s17", "s34")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + PAREN_OPEN + ("s78", "s80", "s82", "s81"))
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
    exp.remove("/en/medical-encyclopedia/h/")
    exp[exp.index("/en/medical-encyclopedia/f/ferritin/")] = R["url_ferritin"]   # inline link (Diagnosis)
    exp[exp.index("/en/medical-encyclopedia/f/ferritin/")] = R["url_ferritin"]   # chip
    i = exp.index("/en/medical-encyclopedia/i/iron-deficiency/"); exp[i:i+1] = [R["url_eisenmangel"], EN_URL, DE_URL]
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    out_txt = strip_code(out)
    for cls in ["ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz", "ma-term-meta",
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p"] + NAMES:
        if out_txt.count(cls) != en_txt.count(cls) and not (lang == "nb" and cls == "112"): probs.append(f"count {cls}: {out_txt.count(cls)} vs {en_txt.count(cls)}")
    if out_txt.count("<a ") != en_txt.count("<a ") + 1: probs.append(f"count <a : {out_txt.count('<a ')} vs {en_txt.count('<a ') + 1}")
    if out_txt.count("<li>") != en_txt.count("<li>") + 2: probs.append(f"count <li>: {out_txt.count('<li>')} vs {en_txt.count('<li>') + 2}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    for k in FIXED: chk = chk.replace(segs[k], "")
    chk = chk.replace("Journal of Hepatology", "JOH").replace("gesundheit.gv.at", "GGA")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)",
                "Frequently asked", "Related terms", "Sources</h2>", "Test your knowledge", "Medical Quiz",
                "Medical Encyclopedia", "German version", "English version", "Deutsche Fassung", "Last updated", "accessed", "Metabolism &amp; Hormones", "iron stores",
                "Iron deficiency", "iron deficiency", "Haemochromatosis", "haemochromatosis", "Hemochromatosis", "Transferrin saturation", "transferrin saturation",
                "Phlebotomy", "phlebotomy", "venesection", "Liver cirrhosis", "liver cirrhosis", "Liver function tests", "liver function tests", "Genetic testing", "genetic test",
                "When to see a doctor", "Call 112", "Dr. med.", " & ", "EU emergency number", "Overview", "Symptoms", "Causes", "Diagnosis", "Treatment", "Outlook", "Everyday life",
                "tiredness", "thalassaemia", "liver cancer", "liver biopsy", "shellfish", "oysters", "National Health Service", "Austrian public health portal",
                "Iron storage disease", "European Association for the Study of the Liver", "per cent", "percent", "Hereditary", "hereditary"]:
        if bad in chk and not (lang == "fr" and bad in ("Sources</h2>", " ;", " .", "Diagnosis", "Symptoms", "Causes", "Treatment", "Overview")):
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
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in ("s78", "s80", "s82"):
        if not (T.get(k, "").startswith("(") and T.get(k, "").endswith(")")): probs.append(f"{k} must be in parentheses ( … )")
    for k in ("s80", "s82", "s83"):
        if "2026" not in T.get(k, ""): probs.append(f"{k} needs 2026")
    if "2022" not in T.get("s78", ""): probs.append("s78 needs 2022")
    if "NHS" not in T.get("s80", ""): probs.append("s80 needs NHS")
    if "gesundheit.gv.at" not in T.get("s82", ""): probs.append("s82 needs gesundheit.gv.at")
    if not T.get("s81", "").endswith(")"): probs.append("s81 must end with ')' (hint: in German)")
    if "112" not in T.get("s54", ""): probs.append("s54 needs 112")
    if T.get("ld_about") != m.TITLE: probs.append("ld_about must equal TITLE")
    if T.get("s3") != m.TITLE: probs.append("s3 must equal TITLE")
    if T.get("s27") != T.get("s65"): probs.append("s27 and s65 (Ferritin) should be identical")
    if "45" not in T.get("s26", ""): probs.append("s26 needs 45")
    if "400" not in T.get("s36", "") or "500" not in T.get("s36", ""): probs.append("s36 needs 400 and 500")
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
