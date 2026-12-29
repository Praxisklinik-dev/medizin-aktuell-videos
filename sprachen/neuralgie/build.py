import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de", "term", "ld_name", "ld_about", "ld_alt1", "ld_alt2"]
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
NAMES = ["112", "STIKO", "NHS", "NICE", "CG173", "MSD", "Bendtsen", "Eur J Neurol", "Gamma Knife", "08/2025"]
FIXED = ["s85", "s87", "s89", "s91", "s93"]
REFMAP = {"s1": "rubric", "s56": "warn_h", "s63": "faq_h", "s72": "rel_h", "s81": "cta_lead", "s83": "cta_btn", "s84": "sources_h", "s95": "note_pattern"}
Q = ("s64", "s66", "s68", "s70", "s82")
DOT = ("s4", "s8", "s28", "s40", "s46", "s49", "s62", "s65", "s67", "s69", "s71", "s95")
COLON = ("s44", "s81")
COMMA = ("s42",)
PAREN = ()
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + PAREN + COMMA)
HEAD = ("s5", "s27", "s29", "s37", "s41", "s47", "s50", "s56", "s63", "s72", "s84", "s9", "s10", "s11")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources</h2>", " ;", " .", "version", "Europe", "rare", "migraine", "alternative", "Antiviral", "Causes</h2>", "Diagnostic", "Traitement", "Symptômes", "patch", "vision", "nerfs", "Gabapentine"),
         "da": ("version", "alternative", "Antiviral", "Occipital", "Intercostal", "Symptomer", "Diagnose", "Behandling", "Gabapentin", "patch"),
         "nb": ("version", "alternative", "Antiviral", "Occipital", "Intercostal", "Symptomer", "Diagnose", "Behandling", "Gabapentin", "patch"),
         "sv": ("version", "alternative", "Antiviral", "Occipital", "Intercostal", "Symtom", "Diagnos", "Behandling", "Gabapentin", "patch"),
         "es": ("sinusitis", "Antiviral", "Diagnóstico", "Tratamiento", "Causas", "Gabapentina", "patch"),
         "it": ("version", "rare", "Antiviral", "Diagnosi", "Trattamento", "Cause", "Gabapentin", "patch", "vision"),
         "fi": ("Occipital", "Intercostal", "Gabapentiini"),
         "tr": ("Gabapentin", "Oksipital", "patch")}
COMMON_ALLOW = ()
EN_FRAG = ["Nervous System</span>", "Overview", "Symptoms and how", "Causes</h2>", "Diagnosis</h2>", "Treatment</h2>", "Prevention and outlook", "Everyday life", "When to see a doctor", "Frequently asked", "Related terms", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "accessed",
           "in English", "(English)", "(German)", "German:", "in German", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.", "(UK)", "999", "Europe",
           "shooting", "electric", "harmless", "painkillers", "shingles", "Shingles", "nerve pain", "lightning", "attacks", "pain-free", "cheek", "jaw", "forehead", "one-sided", "chewing", "brushing teeth", "draughts", "skin area", "burning", "touch hurts", "back of the head", "scalp", "tender", "band-like", "breathing", "coughing", "throat", "tongue", "swallowing", "rare", "stabbing", "electric shock", "toothache", "sinusitis", "cluster headache", "Cluster headache", "migraine", "throbbing", "facial pain", "Numbness", "weakness", "Vessel-nerve", "arterial loop", "nerve root", "virus damages", "older people", "tumours", "vascular malformations", "secondary causes", "Injury", "surgery", "entrapment", "Idiopathic", "no cause found", "clinical", "neurological examination", "guidelines", "thin-slice", "everyone affected", "rule out", "other causes", "Ordinary", "barely work", "first choice", "alternative", "second-line", "poorly tolerated", "procedures", "long-term", "vessel contact", "percutaneous", "balloon compression", "radiosurgery", "delayed", "localised pain", "patches", "patch", "nerve block", "lowers the risk", "vaccination committee", "certain conditions", "Antiviral", "later pain", "runs in phases", "daily attacks", "tend to shorten", "improves over", "over a year", "Soften triggers", "lukewarm", "toothbrush", "scarf", "cold wind", "regularly", "when needed", "pain diary", "cotton clothing", "cool compresses", "Do not drive", "dizziness", "middle age", "double vision", "hearing loss", "blistering rash", "antivirals", "at once", "eye is affected", "hardly possible", "three months", "thunderclap", "paralysis", "speech disturbance", "impaired consciousness", "call 112", "difference between", "neuropathy", "sensory loss", "nerve damage", "constant pain", "tingling", "as in diabetes", "Which medicines", "always need", "MRI scan", "symptoms alone", "go away", "on its own", "within months", "often returns", "control it well", "Occipital", "Intercostal", "Glossopharyngeal", "Trigeminal nerve", "Neuropathic pain", "which nerve", "used first", "Go to the", "guideline on", "updated 2020", "general information", "medical advice", "version", "Trigeminal neuralgia", "Postherpetic", "postherpetic", "vision"]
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
    base = tpl.replace("[[lang]]", lang).replace("[[url_gabapentin]]", R["url_gabapentin"])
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
    en_n = Counter(nums(en))
    del en_n["999"]
    if lang == "nb": en_n["113"] += 1
    if ln != en_n: probs.append(f"nums differ: extra {ln - en_n} missing {en_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    out_txt = strip_code(out)
    for cls in ["ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz", "ma-term-meta",
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p", "<li>", "<a ", "<table", "<tr>", "<td>", "<th>"]:
        if out_txt.count(cls) != tpl_txt.count(cls): probs.append(f"count {cls}: {out_txt.count(cls)} vs {tpl_txt.count(cls)}")
    for nm in NAMES:
        if out_txt.count(nm) != en_txt.count(nm): probs.append(f"count {nm}: {out_txt.count(nm)} vs {en_txt.count(nm)}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|div|span|table|thead|tbody|tr|td|th)[^>]*>', '', chk)
    for k in FIXED: chk = chk.replace(segs[k], "§")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()) + COMMON_ALLOW:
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
    for k in COMMA:
        if not T.get(k, "").endswith(","): probs.append(f"{k} must end with ','")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if T.get("s62", "").count("112") != 1: probs.append("s62 needs 112 once")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if T.get("s3", "").lower() != T.get("term", "").lower(): probs.append("s3 (bold term) must equal term")
    if T.get("ld_about") != T.get("s3") or not T.get("ld_name", "").startswith(T.get("s3", "§")): probs.append("ld_about must equal s3, ld_name must start with s3")
    alts = [T.get("ld_alt1", ""), T.get("ld_alt2", "")]
    if len(set(a.lower() for a in alts)) != 2 or any(a.lower() == T.get("s3", "").lower() for a in alts) or any(a[:1].isupper() for a in alts): probs.append("ld_alt1/ld_alt2 must be two different lowercase synonyms (nerve pain / neuralgic pain)")
    if T.get("s15", "").lower()[:5] != T.get("s73", "").lower()[:5]: probs.append("s15/s73 (postherpetic neuralgia) same term (first 5 letters)")
    if T.get("s79", "") != R["gabapentin"]: probs.append(f"s79 must be {R['gabapentin']!r}")
    if T.get("s12", "").lower()[:5] not in T.get("s28", "").lower() and T.get("s12", "").lower()[:5] not in T.get("s4", "").lower(): probs.append("trigeminal neuralgia term s12 must reappear in s4/s28")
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
