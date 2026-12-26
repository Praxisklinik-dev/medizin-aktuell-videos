import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de", "term", "ld_name", "ld_about", "ld_alt1", "ld_alt2", "ld_alt3"]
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
NAMES = ["112", "0800 111 0 111", "0800 111 0 222", "TelefonSeelsorge", "LONTS", "AWMF", "MHRA", "MedlinePlus", "BtM-Rezept", "U.S. National Library of Medicine"]
SRC_DATES = ("s86", "s88", "s90", "s92")   # source brackets: local date format, compared with EN values substituted
FIXED = ["s85", "s87", "s89"]
REFMAP = {"s56": "warn_h", "s63": "faq_h", "s72": "rel_h", "s81": "cta_lead", "s83": "cta_btn", "s84": "sources_h"}
Q = ("s7", "s11", "s64", "s66", "s68", "s70")
DOT = ("s6", "s10", "s21", "s26", "s28", "s30", "s34", "s38", "s41", "s43", "s45", "s47", "s49", "s50", "s51", "s55", "s62", "s65", "s67", "s69", "s71", "s93")
COLON = ("s23", "s27", "s29", "s40", "s42", "s44", "s81")
PAREN = ("s24",)
COMMA = ("s4", "s36")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + PAREN + COMMA)
HEAD = ("s22", "s31", "s35", "s39", "s46", "s56", "s63", "s72", "s84")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources</h2>", " ;", " .", "Interactions", "interactions", "confusion", "alcool", "constipation", "Constipation", "palliative", "Palliative", "version", "morphine", "fentanyl", "tramadol", "sauna", "diarrh", "migraine", "Naloxone", "naloxone"),
         "da": ("version", "sauna", "morphin", "fentanyl", "tramadol", "receptor"), "nb": ("version", "sauna", "morfin", "fentanyl", "tramadol", "receptor"), "sv": ("version", "sauna", "fentanyl", "tramadol", "receptor"),
         "es": ("alcohol", "sauna", "fentanil", "tramadol", "receptor"), "it": ("nausea", "version", "in German", "confusion", "sauna", "fentanil", "tramadol", "morfina", "palliative", "Naloxone", "naloxone"), "fi": ("sauna", "tramadol", "fibromyalgia"), "tr": ("tramadol", "sauna", "fentanil")}
EN_FRAG = ["Medicines</span>", "How do", "When are", "Side effects", "side effects", "Tolerance", "Interactions</h2>", "Driving", "Safe use", "When to see a doctor", "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "EU emergency number",
           "in English", "(English)", "(German)", "German:", "in German", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "painkillers", "Painkillers", "receptor", "spinal cord", "cancer pain", "Cancer pain", "palliative care", "Palliative care", "constipation", "Constipation", "nausea", "Nausea", "drowsiness", "Drowsiness", "breathing", "alcohol", "sedatives", "surgery", "injury",
           "guideline", "nerve pain", "osteoarthritis", "back pain", "migraine", "fibromyalgia", "laxative", "itching", "sweating", "overdose", "Overdose", "tolerance", "dependence", "Dependence", "addiction", "withdrawal", "restlessness", "diarrhoea", "medical support",
           "sleeping tablets", "serotonin syndrome", "antidepressants", "do not drive", "your doctor", "narcotics", "prescription", "Prescription", "pregnancy", "Pregnancy", "breastfeeding", "newborn", "modified-release", "patches", "Patches", "hot-water", "electric blankets", "absorption", "sticky sides", "fatal", "children", "ambulance", "nasal spray",
           "pinpoint", "shallow", "bluish lips", "three days", "tummy", "vomiting", "confusion", "falls", "control your use", "Call 112", "Give naloxone", "stay with", "in Germany", "Germany", "is free on", "umbrella term", "opium poppy", "synthetic", "stools", "settle",
           "accessed", "Drug Safety", "German Pain Society", "patient guideline", "register", "general information", "medical advice", "beginner", "exam level", "pain management", "Analgesic", "analgesic", "Benzodiazepines", "benzodiazepines", "Opioid dependence", "opioid dependence", "Metamizole", "metamizole", "NSAIDs", "Naloxone", "naloxone", "the EU", "version"]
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
    base = tpl.replace("[[lang]]", lang)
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
        if out_txt.count(nm) != en_txt.count(nm): probs.append(f"count {nm}: {out_txt.count(nm)} vs {en_txt.count(nm)}")
    for nm in ("LONTS", "AWMF", "145/003"):
        if nm not in T.get("s91", ""): probs.append(f"s91 needs {nm}")
    if "S3" not in T.get("s21", "") or "LONTS" not in T.get("s21", ""): probs.append("s21 needs S3 and LONTS")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|div|span)[^>]*>', '', chk)
    for k in FIXED: chk = chk.replace(segs[k], "")
    chk = chk.replace(T.get("s2", ""), "")  # s2 carries the English term on purpose
    if len(re.findall(r'(?<![\wÀ-ſ])opioids(?![\wÀ-ſ])', T.get("s2", ""))) != 1: probs.append("s2 must name the English term opioids once (lower case)")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 60 or "<" in m.TITLE: probs.append("TITLE (<= 60 chars)")
    if not m.TITLE.startswith(T.get("s3", "§")): probs.append("TITLE must start with s3 (the term)")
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
    for k in COMMA:
        if re.search(r'[.:]$', T.get(k, "")): probs.append(f"{k} must not end with '.' or ':'")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if "2026" not in T.get("s93", ""): probs.append("s93 needs 2026")
    if T.get("s62", "").count("112") != 1: probs.append("s62 needs 112 once")
    for nm in ("0800 111 0 111", "0800 111 0 222", "TelefonSeelsorge"):
        if nm not in T.get("s62", ""): probs.append(f"s62 needs {nm}")
    for k in SRC_DATES:
        v = T.get(k, "")
        if "2026" not in v or not re.search(r'(?<!\d)6(?!\d)', v) or not v.startswith("(") or not v.endswith(")"): probs.append(f"{k} must be in parentheses with 6 … 2026")
    if T.get("s88") != T.get("s90"): probs.append("s88/s90 must be identical")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if T.get("s3", "").lower() != T.get("term", "").lower(): probs.append("s3 (bold term) must equal term")
    if T.get("ld_about") != T.get("s3") or not T.get("ld_name", "").startswith(T.get("s3", "§")): probs.append("ld_about must equal s3, ld_name must start with s3")
    alts = [T.get("ld_alt1", ""), T.get("ld_alt2", ""), T.get("ld_alt3", "")]
    if len(set(a.lower() for a in alts)) != 3 or any(a.lower() == T.get("s3", "").lower() for a in alts) or any(a[:1].isupper() for a in alts): probs.append("ld_alt1-3 must be three different lower-case synonyms (opioid analgesics / opiates / strong painkillers)")
    for a, b, what in (("s37", "s73", "benzodiazepines"), ("s16", "s74", "metamizole"), ("s17", "s75", "paracetamol"), ("s52", "s79", "naloxone"), ("s33", "s80", "opioid dependence"), ("s23", "s77", "constipation")):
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
