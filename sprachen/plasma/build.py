import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "short_play", "short_note", "short_title"]
KEYS = list(segs) + EXTRA

def strip_srcdoc(s): return re.sub(r'srcdoc="[^"]*"', '', s)
def tags(s): return Counter(re.findall(r'<(\w+)', strip_srcdoc(s)))
def nums(s):
    s = strip_srcdoc(s)
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<iframe[^>]*>', '', s)
    s = re.sub(r'<figure[^>]*>', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))
# Quellen-Daten (01.06.2025, 28.05.2025, February 2019, 19.02.2019) landesüblich -> beim Zahlenvergleich ausgeklammert, Ziffern über REQ geprüft
DATE_SEGS = ["s72", "s73", "s74", "s75"]
def nums_wo_dates(s, T=None):
    for k in DATE_SEGS:
        s = s.replace((T or segs)[k], "")
    return nums(s)

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self): super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t: self.err.append(f"mismatch </{t}> {self.stack[-3:]}")
        else: self.stack.pop()

tpl_tags = tags(tpl)
en_nums = nums_wo_dates(en)
urls_tpl = re.findall(r'href="([^"]+)"', tpl)
NAMES = ["Buck Institute for Research on Aging", "Buck", "TPE", "IVIG", "Aging Cell", "ClinicalTrials.gov", "NCT06534450", "FDA", "Alzheimer", "Parkinson",
         "Circulate Health", "Circulate", "Guillain-Barré", "YouTube", "Görkem Atalay", "Scientific American", "RAPS", "GEN:", "PMC12341816"]
FIXED = ["s16", "s20", "s71"]
REQ = {"s72": ["GEN: Plasma Exchange in Humans Reduces Biological Age by Over Two Years (", "2025"],
       "s73": ["Buck Institute", "28", "2025"],
       "s74": ["Scientific American: FDA Issues Warning about Young-Blood Transfusions (", "2019"],
       "s75": ["RAPS: FDA Cautions Over Young Donor Blood Transfusions to Treat Aging, Memory Loss (", "19", "2019"]}
REFMAP = {"s2": "in_short", "s46": "faq_h", "s55": "evidence_h", "s56": "evidence_badge", "s57": "studied_in", "s59": "study_type", "s61": "duration",
          "s63": "funding", "s66": "disclaimer_darm", "s67": "short_caption", "s68": "more_on_topic", "s69": "hub_link_text", "s70": "sources"}
Q = ("s4", "s34", "s35", "s43", "s47", "s49", "s51", "s53", "s55")
DOT = ("s1", "s3", "s5", "s6", "s22", "s25", "s27", "s28", "s30", "s36", "s37", "s39", "s40", "s41", "s42", "s48", "s50", "s52", "s54", "s65", "s66", "s67")
COLON = ("s2", "s8", "s10", "s12", "s14", "s17", "s19", "s68")
HEAD = ("s7", "s21", "s26", "s29", "s38", "s46", "s56", "s57", "s59", "s61", "s63", "s70")
NOEND = ("s15", "s23", "s24", "s31", "s32", "s33", "s44", "s45", "s69", "s9", "s11", "s13", "s18", "s58", "s60", "s62", "s64", "s71", "s72", "s73", "s74", "s75")
ALLOW = {"fr": ("Sources", " ;", " .", "Note", "placebo", "patients"), "da": ("placebo",), "nb": ("placebo",), "sv": ("placebo",), "es": ("placebo",),
         "it": ("placebo", "in German", "epigenetic"), "fi": ("placebo",), "tr": ("placebo",)}
EN_FRAG = ["In short", "What is plasma", "The trial", "The results", "Assessment", "Warnings about", "What does this mean", "Limitations of", "What happens next",
           "Frequently asked", "How reliable", "Low reliability", "Studied in", "Study type", "Duration", "Funding", "Note:", "More on this topic", "Sources",
           "Play Short", "in English", "(English)", "(German)", "German version", "in German", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Medizinisch geprüft",
           "ärztlich verantwortet", " the ", " and ", " with ", "whether", " of ", "plasma exchange", "young blood", "biological age", "epigenetic", "healthy",
           "ageing", "aging", "rejuvenation", "albumin solution", "sham treatment", "single-blind", "feasibility", "endpoints", "treatment",
           "patients", "research", "per cent", "percent", "lifespan", "infusions", "mice", "months", "weeks", "years", "clinics", "catheter"]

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
    out = tpl
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    ie = T.get("in_en", "")
    if ie:
        out = out.replace(ie + " ,", ie + ",").replace(ie + " .", ie + ".").replace(ie + " :", ie + ":").replace(ie + " ;", ie + ";")
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if out.count("<script") != en.count("<script"): probs.append("script")
    if "javascript:" in out.lower(): probs.append("js url")
    if '"' in m.TITLE or '"' in T.get("short_title", "") or '"' in T.get("short_play", "") or '"' in T.get("short_note", ""): probs.append("quote in title/short")
    p = WF(); p.feed(strip_srcdoc(out))
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums_wo_dates(out, T)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    if urls != urls_tpl: probs.append(f"urls differ {urls} vs {urls_tpl}")
    so, se = strip_srcdoc(out), strip_srcdoc(en)
    for cls in ["ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-badge", "ma-evidence-note", "ma-evidence-h", "ma-short", "ma-hub-link", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption", "vaPjGQy5d1U", 'data-level="niedrig"', "youtube-nocookie"] + NAMES:
        if so.count(cls) != se.count(cls): probs.append(f"count {cls}: {so.count(cls)} vs {se.count(cls)}")
    if out.count(R["in_en"]) != tpl.count("[[in_en]]"): probs.append("in_en count")
    chk = " | ".join(re.sub(r'</?(strong|em)>', '', v) for v in T.values())
    for k, reqs in REQ.items():
        for r in reqs:
            if r not in T.get(k, ""): probs.append(f"{k} must contain {r!r}")
    for r in sorted({r for rs in REQ.values() for r in rs} | set(NAMES) | {segs[k] for k in FIXED} | {R["disclaimer_darm"], R["short_caption"], R["hub_link_text"], R["short_note"]}, key=len, reverse=True): chk = chk.replace(r, "§")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 110 or "<" in m.TITLE: probs.append("TITLE (<= 110 chars)")
    if not getattr(m, "EXCERPT", "") or len(m.EXCERPT) > 300 or "<" in m.EXCERPT: probs.append("EXCERPT (<= 300 chars, no html)")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k, rk in REFMAP.items():
        if T.get(k) != R[rk]: probs.append(f"{k} must be ref {rk!r}: {R[rk]!r}")
    for k in EXTRA:
        if k != "short_title" and T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k in Q:
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in DOT:
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in COLON:
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading/label must not end with punctuation")
    for k in NOEND:
        if re.search(r'[.:,;]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' ',' or ';'")
    if "Dr" not in T.get("s67", ""): probs.append("s67 caption")
    path = f"{HERE}/{lang}.html"
    open(path, "w", encoding="utf-8").write(out)
    sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
    meta[lang] = dict(title=m.TITLE, seo_title=m.SEO_TITLE, seo_desc=m.SEO_DESC, focus=m.FOCUS, slug=m.SLUG, excerpt=m.EXCERPT, sha=sha, path=path, bytes=len(out.encode("utf-8")))
    status = "OK" if not probs else "PROBLEM " + "; ".join(probs)
    ok_all &= not probs
    print(f"{lang}: {status}  bytes={len(out.encode('utf-8'))} title={len(m.SEO_TITLE)} desc={len(m.SEO_DESC)}")
if not sys.argv[1:]:
    json.dump(meta, open(f"{HERE}/meta.json", "w"), ensure_ascii=False, indent=1)
print("ALL OK" if ok_all else "FIX NEEDED")
