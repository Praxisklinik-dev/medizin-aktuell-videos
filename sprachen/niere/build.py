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
NAMES = ["112", "eGFR", "G1", "G2", "G3a", "G3b", "G4", "G5", "KDIGO", "NICE", "NG203", "NG148", "NHS", "DEGAM", "AWMF", "S3", "SGLT2", "ml/min/1.73", "m²"]
FIXED = ["s102", "s104", "s105", "s107"]
REFMAP = {"s63": "warn_h", "s69": "faq_h", "s89": "rel_h", "s98": "cta_lead", "s100": "cta_btn", "s101": "sources_h"}
Q = ("s70", "s72", "s74", "s76", "s78", "s80", "s82")
DOT = ("s4", "s6", "s18", "s38", "s40", "s48", "s54", "s62", "s68", "s71", "s73", "s75", "s77", "s79", "s81", "s83", "s109")
COLON = ("s5", "s98", "s84")
OPEN = ("s14", "s16", "s44")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + OPEN)
HEAD = ("s13", "s19", "s39", "s41", "s49", "s55", "s63", "s69", "s89", "s101")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources</h2>", " ;", " .", "hormones", "confusion", "sartans", "hypertension", "Hypertension", "potassium", "Potassium"),
         "es": ("proteinuria", "Proteinuria", "reversible"),
         "it": ("proteinuria", "Proteinuria", "confusion", "nausea"),
         "fi": ("proteinuria", "Proteinuria")}
EN_FRAG = ["Kidneys &amp; Urinary", "Overview", "Symptoms", "Causes and risk", "Diagnosis", "Treatment", "Stages", "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "EU emergency number",
           "in English", "(English)", "(German)", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "kidney failure", "Kidney failure", "renal insufficiency", "chronic kidney disease", "Chronic kidney disease", "acute kidney injury", "Acute kidney injury", "kidney function", "Kidney function",
           "tiredness", "breathlessness", "anti-inflammatory", "diarrhoea", "vomiting", "fluid loss", "blood pressure", "blood sugar", "creatinine", "Creatinine", "proteinuria", "Proteinuria", "dialysis", "Dialysis", "potassium", "Potassium",
           "hypertension", "Hypertension", "kidney transplant", "Kidney transplant", "ACE inhibitors", "Haematuria", "Read more",
           "At a glance", "at a glance", "or above", "mildly reduced", "moderately reduced", "severely reduced", "with kidney damage", "waste products", "excess water", "hormones", "blood formation",
           "foamy urine", "itching", "loss of appetite", "nausea", "muscle cramps", "anaemia", "polycystic", "urinary obstruction", "painkillers", "over-the-counter", "ultrasound", "albumin-to-creatinine",
           "sartans", "stopping smoking", "final stage", "weight gain", "medicines reviewed", "chest pain", "muscle weakness", "irregular heartbeat", "confusion", "consciousness",
           "by chance", "kidney team", "ibuprofen or diclofenac", "pharmacist", "dehydration", "permanently weakened", "reversible", "Follow-up", "previous level", "laboratory values", "exam level", "beginner",
           "primary care", "Germany)", "accessed November", "general information", "medical advice", "in short:", "In short", "116 117", "S3 guideline", "Care of patients", "not requiring dialysis"]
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
    base = tpl.replace("[[title]]", m.TITLE).replace("[[lang]]", lang)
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
    for cls in ["ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz", "ma-term-meta",
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p", "<table", "<tr", "<td", "<th", "ma-kasten"] + NAMES:
        if out_txt.count(cls) != en_txt.count(cls) and not (lang == "nb" and cls == "112"): probs.append(f"count {cls}: {out_txt.count(cls)} vs {en_txt.count(cls)}")
    if out_txt.count("<a ") != en_txt.count("<a "): probs.append(f"count <a : {out_txt.count('<a ')} vs {en_txt.count('<a ')}")
    if out_txt.count("<li>") != en_txt.count("<li>"): probs.append(f"count <li>: {out_txt.count('<li>')} vs {en_txt.count('<li>')}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    for k in FIXED: chk = chk.replace(segs[k], "")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 45 or "<" in m.TITLE: probs.append("TITLE must be the short term name (<= 45 chars)")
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
    for k in OPEN:
        if not T.get(k, "").endswith("("): probs.append(f"{k} must end with '('")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if "2026" not in T.get("s109", ""): probs.append("s109 needs 2026")
    if "112" not in T.get("s68", ""): probs.append("s68 needs 112")
    if "DEGAM" not in T.get("s103", "") or "AWMF" not in T.get("s103", "") or "S3" not in T.get("s103", ""): probs.append("s103 needs S3, DEGAM, AWMF")
    for k in ("s106", "s108"):
        if "2026" not in T.get(k, "") or not T.get(k, "").startswith("(") or not T.get(k, "").endswith(")"): probs.append(f"{k} must be '(accessed November 2026)' translated, in parentheses")
    if "CKD" not in T.get("s2", "") and "(" not in T.get("s2", ""): probs.append("s2 should contain the national abbreviation for chronic kidney disease in parentheses")
    if T.get("ld_about") != m.TITLE: probs.append("ld_about must equal TITLE")
    if not T.get("ld_alt1") or not T.get("ld_alt2") or T.get("ld_alt1") == T.get("ld_alt2"): probs.append("ld_alt1/ld_alt2 must be two different synonyms")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if T.get("s3", "").lower() != m.TITLE.lower().split(" (")[0].lower() and T.get("s3", "").lower() not in m.TITLE.lower(): probs.append("s3 (bold term) should match TITLE")
    if T.get("s17", "").lower()[:5] != T.get("s85", "").lower()[:5] or T.get("s17", "").lower()[:5] != T.get("s93", "").lower()[:5]: probs.append("s17/s85/s93 (proteinuria) should use the same term")
    if T.get("s15") != T.get("s90"): probs.append("s15 and s90 (eGFR) must be identical")
    if T.get("s51", "").lower()[:5] != T.get("s91", "").lower()[:5]: probs.append("s51/s91 (creatinine) same term")
    if T.get("s59", "").lower()[:4] != T.get("s92", "").lower()[:4]: probs.append("s59/s92 (dialysis) same term")
    if T.get("s53", "").lower()[:4] != T.get("s97", "").lower()[:4]: probs.append("s53/s97 (potassium) same term")
    if T.get("s43", "").lower()[:5] != T.get("s95", "").lower()[:5]: probs.append("s43/s95 (diabetes) same term")
    for k in ("s23", "s26", "s29", "s32", "s35"):
        if T.get(k) != segs[k]: probs.append(f"{k} (stage label) must stay '{segs[k]}'")
    path = f"{HERE}/{lang}.html"
    open(path, "w", encoding="utf-8").write(out)
    sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
    ld = re.search(r'<script type="application/ld\+json">.*?</script>', out, re.S).group(0)
    body = out.replace(ld, "<!-- MA-LD-PLACEHOLDER -->")
    bpath = f"{HERE}/body_{lang}.html"
    open(bpath, "w", encoding="utf-8").write(body)
    open(f"{HERE}/ld_{lang}.txt", "w", encoding="utf-8").write(ld)
    meta[lang] = dict(title=m.TITLE, seo_title=m.SEO_TITLE, seo_desc=m.SEO_DESC, focus=m.FOCUS, slug=m.SLUG, sha=sha, path=path, bytes=len(out.encode("utf-8")),
                      body_sha=hashlib.sha256(body.encode("utf-8")).hexdigest(), body_path=bpath, body_bytes=len(body.encode("utf-8")), ld_len=len(ld))
    status = "OK" if not probs else "PROBLEM " + "; ".join(probs)
    ok_all &= not probs
    print(f"{lang}: {status}  bytes={len(out.encode('utf-8'))} title={len(m.SEO_TITLE)} desc={len(m.SEO_DESC)}")
if not sys.argv[1:]:
    json.dump(meta, open(f"{HERE}/meta.json", "w"), ensure_ascii=False, indent=1)
print("ALL OK" if ok_all else "FIX NEEDED")
