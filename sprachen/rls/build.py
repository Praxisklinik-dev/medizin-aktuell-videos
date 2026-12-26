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
NAMES = ["RLS", "(RLS)", "112", "AASM", "IRLSSG", "DGN", "DGSM", "AWMF", "S2k", "Willis-Ekbom"]
FIXED = ["s73"]
S74_PREFIX = "International Restless Legs Syndrome Study Group (IRLSSG):"
REFMAP = {"s47": "warn_h", "s53": "faq_h", "s60": "rel_h", "s69": "cta_lead", "s71": "cta_btn", "s72": "sources_h"}
Q = ("s54", "s56", "s58")
DOT = ("s5", "s7", "s13", "s21", "s27", "s44", "s46", "s52", "s55", "s57", "s59", "s76")
COLON = ("s69",)
OPEN = ("s9",)
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + OPEN)
HEAD = ("s6", "s8", "s14", "s22", "s28", "s45", "s47", "s53", "s60", "s72")
IN_EN_TPL = tpl.count("[[in_en]]")
EN_FRAG = ["Nervous System", "Overview", "Symptoms", "Causes", "Diagnosis", "Treatment", "Outlook", "iron deficiency", "Iron deficiency", "sleep hygiene", "Sleep hygiene",
           "kidney failure", "dialysis", "insomnia", "Insomnia", "dopamine agonists", "Dopamine agonists", "opioids", "polysomnography", "Polysomnography",
           "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "EU emergency number",
           "German Society", "German Sleep", "in English", "(English)", "(German)", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "tiredness", "breathlessness", "the same day", "quality of life", "blood count", "iron stores", "daytime", "pregnancy", "guidelines", "Magnesium deficiency", "footbath",
           "thrombosis", "chest pain", "urge to move", "antidepressants", "antihistamines", "kidney", "in the evening", "at night", "Ekbom disease", "messenger substance",
           "runs in families", "heavy burden", "nerve damage", "anti-sickness", "transferrin saturation", "sleep study", "unclear cases", "lowest possible", "life-threatening",
           "worthwhile", "exam level", "beginner", "in severe cases", "S2k guideline", "periodic limb", "Periodic limb", "leg jerks", "people feel", "distressing", "treated well",
           "Seek medical", "see a doctor", "restless legs syndrome", "Restless legs syndrome", "Willis-Ekbom disease", "116 117"]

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
    base = tpl.replace("[[title]]", m.TITLE).replace("[[lang]]", lang).replace("[[url_eisenmangel]]", R["url_eisenmangel"]).replace("[[url_ferritin]]", R["url_ferritin"]).replace("[[links_en]]", R["links_en"])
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
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p"] + NAMES:
        if out_txt.count(cls) != en_txt.count(cls) and not (lang == "nb" and cls == "112"): probs.append(f"count {cls}: {out_txt.count(cls)} vs {en_txt.count(cls)}")
    if out_txt.count("alpha-2-delta") + out_txt.count("alfa-2-delta") != en_txt.count("alpha-2-delta"): probs.append("alpha/alfa-2-delta count")
    if out_txt.count("<a ") != en_txt.count("<a ") + 1: probs.append(f"count <a : {out_txt.count('<a ')} vs {en_txt.count('<a ') + 1}")
    if out_txt.count("<li>") != en_txt.count("<li>") + 2: probs.append(f"count <li>: {out_txt.count('<li>')} vs {en_txt.count('<li>') + 2}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    if out.count(R["links_en"]) != 1: probs.append("links_en count != 1")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    for k in FIXED: chk = chk.replace(segs[k], "")
    chk = chk.replace(S74_PREFIX, "")
    for bad in EN_FRAG:
        if bad in chk and not (lang == "fr" and bad in ("Sources</h2>", " ;", " .", "Causes", "Symptoms")) and not (lang == "nb" and bad == "113"):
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
    if not T.get("s74", "").startswith(S74_PREFIX): probs.append(f"s74 must start with {S74_PREFIX!r}")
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
    if "2026" not in T.get("s76", ""): probs.append("s76 needs 2026")
    if "112" not in T.get("s52", ""): probs.append("s52 needs 112")
    if "DGN" not in T.get("s75", "") or "DGSM" not in T.get("s75", "") or "AWMF" not in T.get("s75", ""): probs.append("s75 needs DGN, DGSM, AWMF")
    if "RLS" not in T.get("s2", ""): probs.append("s2 needs RLS")
    if "(RLS)" not in T.get("s5", ""): probs.append("s5 needs (RLS)")
    if T.get("ld_about") != m.TITLE: probs.append("ld_about must equal TITLE")
    if T.get("ld_alt2", "") in ("", "RLS") or "Willis" not in T.get("ld_alt2", ""): probs.append("ld_alt2 must be the Willis-Ekbom name in the target language")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if T.get("s16", "").lower()[:4] != T.get("s61", "").lower()[:4]: probs.append("s61 (iron deficiency chip) and s16 (inline) should use the same term")
    if T.get("s24", "").lower()[:5] != T.get("s62", "").lower()[:5]: probs.append("s62 (ferritin chip) and s24 (inline) should use the same term")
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
