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
NAMES = ["112", "B12", "HbA1c", "Guillain-Barré", "NICE", "CG173", "S1", "DGN", "AWMF", "NVL", "KBV"]
FIXED = ["s73"]
REFMAP = {"s44": "warn_h", "s51": "faq_h", "s58": "rel_h", "s67": "cta_lead", "s69": "cta_btn", "s72": "sources_h"}
Q = ("s52", "s54", "s56", "s71")
DOT = ("s4", "s8", "s14", "s25", "s29", "s31", "s41", "s43", "s50", "s53", "s55", "s57", "s76")
COLON = ("s67", "s70")
PAREN = ("s21", "s27")
COMMA = ()
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + PAREN + COMMA)
HEAD = ("s5", "s9", "s15", "s26", "s32", "s42", "s44", "s51", "s58", "s72")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources</h2>", " ;", " .", "version", "Diagnostic", "diabetes", "alcool", "infections", "Vitamine", "vitamine", "Pregabalin", "Gabapentin", "capsaïcine", "amitriptyline", "duloxétine", "métformine", "physiothérapie", "Symptômes", "Traitement", "Causes", "Diagnostic</h2>", "Physiothérapie", "métabolisme", "capsaicine", "syndrome", "patch", "progression", "vision", "digestion", "nerfs"),
         "da": ("version", "diabetes", "alkohol", "infektioner", "Pregabalin", "Gabapentin", "metformin", "amitriptylin", "duloxetin", "capsaicin", "Symptomer", "Diagnose", "Behandling", "Prognose", "progression", "nerves"),
         "nb": ("version", "diabetes", "alkohol", "infeksjoner", "Pregabalin", "Gabapentin", "metformin", "amitriptylin", "duloksetin", "kapsaicin", "Symptomer", "Diagnose", "Behandling", "Prognose", "nerves"),
         "sv": ("version", "diabetes", "alkohol", "infektioner", "Pregabalin", "Gabapentin", "metformin", "amitriptylin", "duloxetin", "kapsaicin", "Symtom", "Diagnos", "Behandling", "Prognos", "progression"),
         "es": ("alcohol", "diabetes", "Pregabalina", "Gabapentina", "metformina", "amitriptilina", "duloxetina", "capsaicina", "Diagnóstico", "Tratamiento", "Causas", "metabolism"),
         "it": ("version", "diabete", "Pregabalin", "Gabapentin", "metformina", "amitriptilina", "duloxetina", "capsaicina", "Diagnosi", "Trattamento", "Cause", "Prognosi", "metabolism", "progression", "vision", "autonomic", "digestion"),
         "fi": ("diabetes", "alkoholi", "Pregabaliini", "Gabapentiini", "metformiini", "amitriptyliini", "duloksetiini", "kapsaisiini"),
         "tr": ("diyabet", "alkol", "Pregabalin", "Gabapentin", "metformin", "amitriptilin", "duloksetin", "kapsaisin")}
COMMON_ALLOW = ("pregabalin", "gabapentin", "Pregabalin", "Gabapentin", "metformin", "capsaicin", "vegan")
EN_FRAG = ["Nervous System</span>", "Overview", "Symptoms</h2>", "Causes and risk", "Diagnosis</h2>", "Treatment</h2>", "Outlook", "When to see a doctor", "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "EU emergency number", "Also of interest",
           "in English", "(English)", "(German)", "German:", "in German", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "peripheral nerves", "spinal cord", "polyneuropathy", "Polyneuropathy", "tingling", "numbness", "Numbness", "burning", "both feet", "in Germany", "Germany", "diabetes", "alcohol", "heart rate", "digestion", "bladder", "nerve fibres", "muscle weakness", "autonomic", "Autonomic",
           "stocking pattern", "pins and needles", "nerve pain", "Nerve pain", "at night", "unsteady", "in the dark", "dizziness", "kidney failure", "thyroid", "cancer drugs", "chemotherapy", "infections", "inflammatory", "inherited", "no cause is found",
           "tuning fork", "reflexes", "blood sugar", "liver", "Nerve conduction", "nerve conduction", "lumbar puncture", "nerve biopsy", "painkillers", "Guidelines", "guidelines", "patch", "Physiotherapy", "physiotherapy", "balance training", "falls", "foot care", "shoes",
           "progression", "recover", "pressure sores", "same day", "Call 112", "breathing", "swallowing", "one-sided", "speech", "vision", "reversed", "vegan", "stomach surgery", "metformin", "acid-reducing", "B vitamins",
           "Diabetic polyneuropathy", "Neuropathic pain", "Nerve conduction velocity", "Vitamin B12", "vitamin B12", "syndrome", "Carpal tunnel", "carpal tunnel", "Pregabalin", "pregabalin", "gabapentin", "duloxetine", "amitriptyline", "capsaicin",
           "beginner", "exam level", "metabolism", "nerves", "tingling hands", "guideline", "German Society", "German National", "German Medical", "general information", "medical advice", "the EU", "version"]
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
    base = tpl.replace("[[lang]]", lang).replace("[[url_pregabalin]]", R["url_pregabalin"]).replace("[[url_gabapentin]]", R["url_gabapentin"])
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
    if lang == "nb": en_n["113"] += 1
    if ln != en_n: probs.append(f"nums differ: extra {ln - en_n} missing {en_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    out_txt = strip_code(out)
    for cls in ["ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-term-rel", "ma-term-cta", "ma-term-src", "ma-term-note", "ma-term-syn", "ma-term-kurz", "ma-term-meta", "ma-hub-link",
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p", "<li>", "<a "]:
        if out_txt.count(cls) != tpl_txt.count(cls): probs.append(f"count {cls}: {out_txt.count(cls)} vs {tpl_txt.count(cls)}")
    for nm in NAMES:
        if out_txt.count(nm) != en_txt.count(nm): probs.append(f"count {nm}: {out_txt.count(nm)} vs {en_txt.count(nm)}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|div|span)[^>]*>', '', chk)
    for k in FIXED: chk = chk.replace(segs[k], "")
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
    for k in PAREN:
        if not T.get(k, "").endswith("("): probs.append(f"{k} must end with '('")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if "2026" not in T.get("s76", ""): probs.append("s76 needs 2026")
    if T.get("s50", "").count("112") != 1: probs.append("s50 needs 112 once")
    for k, nm in (("s74", "S1"), ("s74", "DGN"), ("s74", "AWMF"), ("s75", "NVL"), ("s75", "KBV"), ("s75", "AWMF")):
        if nm not in T.get(k, ""): probs.append(f"{k} needs {nm}")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if T.get("s3", "").lower() != T.get("term", "").lower(): probs.append("s3 (bold term) must equal term")
    if T.get("ld_about") != T.get("s3") or not T.get("ld_name", "").startswith(T.get("s3", "§")): probs.append("ld_about must equal s3, ld_name must start with s3")
    alts = [T.get("ld_alt1", ""), T.get("ld_alt2", "")]
    if len(set(a.lower() for a in alts)) != 2 or any(a.lower() == T.get("s3", "").lower() for a in alts) or any(not a[:1].isupper() for a in alts): probs.append("ld_alt1/ld_alt2 must be two different capitalised synonyms (Polyneuropathy / Peripheral neuropathy)")
    for a, b, what in (("s18", "s59", "diabetic polyneuropathy"), ("s13", "s60", "neuropathic pain"), ("s7", "s61", "autonomic"), ("s30", "s62", "nerve conduction"), ("s20", "s63", "vitamin B12"), ("s24", "s64", "Guillain-Barré"), ("s34", "s66", "pregabalin")):
        if T.get(a, "").lower()[:5] != T.get(b, "").lower()[:5]: probs.append(f"{a}/{b} ({what}) same term (first 5 letters)")
    if T.get("s34", "").lower() != T.get("s66", "").lower(): probs.append("s34/s66 pregabalin identical (case aside)")
    if "B12" not in T.get("s20", "") or "B12" not in T.get("s63", ""): probs.append("s20/s63 need B12")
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
