import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de", "ld_name", "ld_about", "ld_alt"]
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
en_txt = strip_code(en)
tpl_txt = strip_code(tpl)
NAMES = ["112", "116 117", "0800 111 0 111", "TelefonSeelsorge", "NHS", "GABA", "UK Teratology Information Service"]
SRC_DATES = ("s98", "s100", "s102", "s104", "s106")   # source dates: local format, compared with EN values substituted
FIXED = ["s97", "s99", "s101", "s103", "s105"]
REFMAP = {"s66": "warn_h", "s75": "faq_h", "s84": "rel_h", "s93": "cta_lead", "s95": "cta_btn", "s96": "sources_h"}
Q = ("s76", "s78", "s80", "s82")
DOT = ("s8", "s14", "s26", "s31", "s34", "s41", "s44", "s52", "s55", "s57", "s61", "s62", "s63", "s64", "s65", "s74", "s77", "s79", "s81", "s83", "s107")
COLON = ("s93",)
PAREN = ("s24", "s28", "s38", "s50", "s59")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + PAREN)
HEAD = ("s9", "s15", "s27", "s35", "s45", "s56", "s58", "s66", "s75", "s84", "s96")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources</h2>", " ;", " .", "Interactions", "interactions", "confusion", "vision", "Gabapentine", "gabapentine", "GABA", "alcool", "focal", "absorption", "version"),
         "da": ("version",), "nb": ("version",), "sv": ("version",),
         "es": ("alcohol", "focal"), "it": ("nausea", "vision", "focal", "version", "allergic", "in German", "confusion"), "fi": (), "tr": ()}
EN_FRAG = ["Medicines</span>", "Overview", "Uses</h2>", "Taking it", "Side effects", "side effects", "Breathing problems", "Pregnancy", "Everyday life", "When to see a doctor", "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "EU emergency number",
           "in English", "(English)", "(German)", "German:", "in German", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "nerve pain", "Nerve pain", "pregnancy", "dependence", "Dependence", "withdrawal", "drowsiness", "dizziness", "Dizziness", "sleepiness", "seizures", "Seizures", "epilepsy", "Epilepsy", "neuropathy", "Neuropathy", "anti-seizure", "Anti-seizure", "antiepileptic", "Antiepileptic", "opioids", "Opioids", "benzodiazepines", "Benzodiazepines",
           "weight gain", "Weight gain", "oedema", "suicidal", "breathing", "doctor", "accessed", "reviewed", "shingles", "Shingles", "messenger", "kidneys", "first-line", "Off-label", "off-label", "Antacids", "antacids", "absorption", "anxiety", "sweating", "nausea", "blurred", "dry mouth", "headache", "memory", "falls", "allergic", "throat", "rash",
           "alcohol", "misuse", "addicted", "controlled medicine", "breastfeeding", "the baby", "machinery", "driving", "sleeping tablets", "sedatives", "family", "mood", "bluish", "confused", "harming", "tongue", "blisters", "crisis line", "around the clock", "surgery hours", "out-of-hours", "in Germany", "Germany",
           "a few weeks", "regularly", "worried", "gradually", "sedation", "interactions", "beginner", "exam level", "general information", "medical advice", "the EU", "the UK", "version", "Prescription drug", "Respiratory depression", "Postherpetic", "focal", "Focal"]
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
    base = tpl.replace("[[title]]", m.TITLE).replace("[[lang]]", lang).replace("[[url_preg]]", R["url_preg"])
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
    # numbers: compare with source-date segments replaced by their EN originals
    out_cmp = out
    for k in SRC_DATES:
        if T.get(k): out_cmp = out_cmp.replace(T[k], segs[k], 1)
    ln = nums(out_cmp)
    en_n = Counter(nums(en))
    if lang == "nb": en_n["113"] += 1
    if ln != en_n: probs.append(f"nums differ: extra {ln - en_n} missing {en_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    out_txt = strip_code(out)
    for cls in ["ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz", "ma-term-meta",
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p", "<li>", "<a "]:
        if out_txt.count(cls) != tpl_txt.count(cls): probs.append(f"count {cls}: {out_txt.count(cls)} vs {tpl_txt.count(cls)}")
    for nm in NAMES:
        if out_txt.count(nm) != en_txt.count(nm) and not (lang == "nb" and nm == "112"): probs.append(f"count {nm}: {out_txt.count(nm)} vs {en_txt.count(nm)}")
    if "FDA" not in T.get("s52", ""): probs.append("s52 must name the FDA")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    for k in FIXED: chk = chk.replace(segs[k], "")
    chk = chk.replace(T.get("s2", ""), "")  # s2 carries the English term on purpose
    chk = chk.replace(T.get("s57", ""), "").replace("UK Teratology Information Service", "")
    if len(re.findall(r'(?<![\wÀ-ſ])gabapentin(?![\wÀ-ſ])', T.get("s2", ""))) != 1: probs.append("s2 must name the English term gabapentin once (lower case)")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 40 or "<" in m.TITLE: probs.append("TITLE must be the drug name (<= 40 chars)")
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
    for k in PAREN:
        if not T.get(k, "").endswith("("): probs.append(f"{k} must end with '('")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if "2026" not in T.get("s107", ""): probs.append("s107 needs 2026")
    if T.get("s72", "").count("112") != 2: probs.append("s72 needs 112 twice")
    if "0800 111 0 111" not in T.get("s74", "") or "116 117" not in T.get("s74", ""): probs.append("s74 needs 0800 111 0 111 and 116 117")
    for k in SRC_DATES:
        v = T.get(k, "")
        if "2026" not in v or "16" not in v or not v.startswith("(") or not v.endswith(")"): probs.append(f"{k} must be in parentheses with 16 … 2026")
    for k, need in (("s98", "02/2026"), ("s100", "02/2026"), ("s102", "02/2026"), ("s104", "12/2019"), ("s106", "07/2024")):
        if need not in T.get(k, ""): probs.append(f"{k} needs {need}")
    if not (T.get("s98") == T.get("s100") == T.get("s102")): probs.append("s98/s100/s102 must be identical")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if T.get("s3", "").lower() != m.TITLE.lower(): probs.append("s3 (bold term) must equal TITLE")
    if T.get("ld_about") != T.get("s3") or not T.get("ld_name", "").startswith(m.TITLE): probs.append("ld_about must equal s3, ld_name must start with TITLE")
    if not T.get("ld_alt") or T.get("ld_alt").lower() == T.get("s3", "").lower(): probs.append("ld_alt must be the local word for gabapentinoid")
    for a, b, what in (("s13", "s85", "pregabalin"), ("s25", "s86", "neuropathy"), ("s23", "s87", "PHN"), ("s18", "s88", "epilepsy"), ("s5", "s89", "anti-seizure"), ("s47", "s90", "opioids"), ("s51", "s91", "respiratory depression")):
        if T.get(a, "").lower()[:5] != T.get(b, "").lower()[:5]: probs.append(f"{a}/{b} ({what}) same term")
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
