import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de", "url_rls", "ld_name", "ld_about", "ld_alt2", "ld_alt3"]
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
tpl_txt = strip_code(tpl)
NAMES = ["112", "PSG", "EEG", "EOG", "EMG", "AHI", "CPAP", "REM", "DGSM", "AWMF", "S3", "NHS", "MedlinePlus", "Harvard"]
FIXED = ["s94", "s96", "s98"]
REFMAP = {"s66": "warn_h", "s72": "faq_h", "s81": "rel_h", "s90": "cta_lead", "s92": "cta_btn", "s93": "sources_h"}
Q = ("s20", "s48", "s73", "s75", "s77", "s79")
DOT = ("s6", "s19", "s41", "s42", "s43", "s44", "s45", "s47", "s51", "s53", "s54", "s55", "s57", "s61", "s62", "s65", "s71", "s74", "s76", "s78", "s80", "s102")
COLON = ("s8", "s63", "s90")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s7", "s40", "s46", "s52", "s56", "s58", "s66", "s72", "s81", "s93")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources</h2>", " ;", " .", "apnée", "Polysomnographie", "polysomnographie", "muscle", "questionnaire"),
         "da": ("restless legs", "Restless legs"), "nb": ("restless legs", "Restless legs"), "sv": ("restless legs", "Restless legs"),
         "es": ("insomnio",), "it": ("video",), "fi": (), "tr": ()}
EN_FRAG = ["Diagnostics", "Overview", "When is the test", "Preparation", "What happens", "abnormal results", "Limitations", "Risks</h2>", "Everyday life", "Related terms", "Frequently asked", "Sources</h2>", "Test your knowledge", "Medical Quiz", "Medical Encyclopedia", "Last updated", "EU emergency number",
           "in English", "(English)", "(German)", "German:", "in German", "Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Dr. med.",
           "Polysomnography", "polysomnography", "sleep study", "Sleep study", "sleep laboratory", "sleep lab", "sleep test", "brain waves", "Brain waves", "sleep stages", "Sleep stages", "sleep apnoea", "sleep apnea", "narcolepsy", "Narcolepsy", "sleepwalking", "Sleepwalking", "restless legs", "Restless legs",
           "periodic limb", "daytime sleepiness", "sleep efficiency", "sleep diary", "microsleep", "first-night", "oxygen", "breathing", "overnight", "heart rhythm", "muscle", "snoring", "body position", "home test", "home device", "polygraphy", "Polygraphy",
           "multiple sleep latency", "Multiple sleep latency", "REM sleep behaviour", "sleep attacks", "chest pain", "surgery hours", "on-call", "fitness to drive", "bed partner", "adhesive", "electrodes", "questionnaire", "sleeping tablets", "caffeine", "insomnia", "Insomnia",
           "updated", "reviewed", "undated", "accessed", "German Sleep Society", "S3 guideline", "sleep-related", "in adults", "exam level", "beginner", "general information", "medical advice", "116 117 is", "Germany"]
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
    base = tpl.replace("[[title]]", m.TITLE).replace("[[lang]]", lang).replace("[[url_rls]]", R["url_rls"])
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
                "<details>", "<summary>", "<h2", "<strong>", "<aside", "<section", "<ul", "<p", "<li>", "<a "]:
        if out_txt.count(cls) != tpl_txt.count(cls): probs.append(f"count {cls}: {out_txt.count(cls)} vs {tpl_txt.count(cls)}")
    for nm in NAMES:
        if out_txt.count(nm) != en_txt.count(nm) and not (lang == "nb" and nm == "112"): probs.append(f"count {nm}: {out_txt.count(nm)} vs {en_txt.count(nm)}")
    exp_in_en = IN_EN_TPL + (1 if R["in_en"] in R["crumb"] else 0)
    if out.count("[[in_en]]") or out.count(R["in_en"]) != exp_in_en: probs.append(f"in_en count {out.count(R['in_en'])} != {exp_in_en}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out_txt)
    for k in FIXED: chk = chk.replace(segs[k], "")
    chk = chk.replace(T.get("s2", ""), "")  # s2 carries the English term on purpose
    if "polysomnography" not in T.get("s2", "") or T.get("s2", "").count("polysomnography") != 1: probs.append("s2 must name the English term polysomnography once")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 50 or "<" in m.TITLE: probs.append("TITLE must be the term name (<= 50 chars)")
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
    for k in ("crumb", "in_en", "version_en", "version_de", "url_rls"):
        if T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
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
    if "2026" not in T.get("s102", ""): probs.append("s102 needs 2026")
    if "112" not in T.get("s71", "") or "116 117" not in T.get("s71", ""): probs.append("s71 needs 112 and 116 117")
    if "DGSM" not in T.get("s101", "") or "AWMF" not in T.get("s101", "") or "063-001" not in T.get("s101", "") or "2.0" not in T.get("s101", ""): probs.append("s101 needs DGSM, AWMF 063-001, 2.0")
    if "S3" not in T.get("s100", "") or "(" not in T.get("s100", ""): probs.append("s100 needs S3 and the hint (in German) in parentheses")
    for k in ("s95", "s97", "s99", "s101"):
        if "2026" not in T.get(k, "") or not T.get(k, "").startswith("(") or not T.get(k, "").endswith(")"): probs.append(f"{k} must be in parentheses with 2026")
    if "09/2024" not in T.get("s95", "") or "05/2026" not in T.get("s97", "") or "01/2023" not in T.get("s101", ""): probs.append("keep 09/2024, 05/2026, 01/2023 as in EN")
    if not T.get("s2", "").split(" ")[0].endswith(":"): probs.append("s2 must start with the word for 'also:'")
    if "PSG" not in T.get("s2", ""): probs.append("s2 needs PSG")
    if T.get("s3", "").lower() != m.TITLE.lower().split(" (")[0].lower(): probs.append("s3 (bold term) must equal TITLE without the parenthesis")
    if T.get("ld_about") != T.get("s3"): probs.append("ld_about must equal s3")
    if not T.get("ld_alt2") or not T.get("ld_alt3") or T.get("ld_alt2") == T.get("ld_alt3") or "PSG" in (T.get("ld_alt2",""), T.get("ld_alt3","")): probs.append("ld_alt2/ld_alt3 must be two different synonyms (not PSG)")
    if T.get("s33", "").lower()[:4] != T.get("s87", "").lower()[:4]: probs.append("s33/s87 (restless legs) same term")
    if T.get("s5", "").lower()[:5] != T.get("s82", "").lower()[:5]: probs.append("s5/s82 (sleep apnoea) same term")
    if T.get("s26", "").lower()[:5] != T.get("s84", "").lower()[:5]: probs.append("s26/s84 (narcolepsy) same term")
    if T.get("s18", "").lower()[:5] != T.get("s83", "").lower()[:5]: probs.append("s18/s83 (polygraphy) same term")
    if T.get("s28", "").lower()[:5] != T.get("s85", "").lower()[:5]: probs.append("s28/s85 (MSLT) same term")
    if T.get("s32", "").lower()[:5] != T.get("s86", "").lower()[:5]: probs.append("s32/s86 (REM) same term")
    if T.get("s12", "").lower()[:4] != T.get("s89", "").lower()[:4]: probs.append("s12/s89 (sleep stages) same term")
    if T.get("s23") != "CPAP" or T.get("s88") != "CPAP" or T.get("s10") != "EEG": probs.append("s23/s88 must be CPAP, s10 EEG")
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
