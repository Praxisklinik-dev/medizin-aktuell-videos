import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", "Does semaglutide slow ageing? What epigenetic clocks show")
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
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
# Quellen-Daten (14.07.2026, 02.06.2026) landesüblich -> beim Zahlenvergleich ausgeklammert
DATE_SEGS = ["s74", "s76"]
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
urls_tpl = set(re.findall(r'href="([^"]+)"', tpl))
NAMES = ["GLP-1", "Ozempic", "Wegovy", "University of California San Diego", "Nature Communications", "PhenoAge", "GrimAge", "DunedinPACE", "PCGrimAge", "Albert Higgins-Chen", "Nature Aging", "SELECT", "New England Journal of Medicine", "Novo Nordisk", "YouTube", "Görkem Atalay", "NIH", "James B. Pendleton Charitable Trust", "Corley MJ", "McComsey GA", "ScienceDaily", "Technology Networks", "UC San Diego Today", "Higgins-Chen AT", "PMC9586209", "American College of Cardiology", "NEJM", "PC"]
FIXED = ["s72", "s73", "s75", "s77", "s78", "s79"]  # Quellentitel unverändert (englisch)
S74_HEAD = "ScienceDaily ("
S76_HEAD = "UC San Diego Today: Study: Popular GLP-1 Drug May Slow Down Biological Aging ("

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = importlib.import_module(lang)
    T = dict(m.T)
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
    urls = set(re.findall(r'href="([^"]+)"', out))
    if urls != urls_tpl: probs.append(f"urls differ {urls - urls_tpl} {urls_tpl - urls}")
    for a, b in (("HIV", "VIH"), ("DNA", "ADN")):
        so, se = strip_srcdoc(out), strip_srcdoc(en)
        if so.count(a) + so.count(b) != se.count(a): probs.append(f"count {a}/{b}: {so.count(a)+so.count(b)} vs {se.count(a)}")
    for cls in ["ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-badge", "ma-evidence-note", "ma-evidence-h", "ma-short", "ma-hub-link", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption", "4jsI1Qryj88", 'data-level="mittel"', "youtube-nocookie"] + NAMES:
        if strip_srcdoc(out).count(cls) != strip_srcdoc(en).count(cls): probs.append(f"count {cls}: {strip_srcdoc(out).count(cls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)", "Frequently asked", "In short", "Play Short", "General information", "Sources</h3>", "Moderate reliability", "How reliable", "Studied in", "Study type", "Duration</b>", "Funding</b>", "per cent", " percent ", "percentage", "More on this", "Note:", "Last updated", "The study</h2>", "The results</h2>", "Assessment</h2>"]:
        if bad in re.sub(r'href="[^"]*"', 'href=""', out) and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .")): probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    if m.LANG != lang: probs.append("LANG")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    if not T.get("s74", "").startswith(S74_HEAD): probs.append("s74 must keep 'ScienceDaily ('")
    if not T.get("s76", "").startswith(S76_HEAD): probs.append("s76 must keep the English title up to '('")
    if "14" not in T.get("s74", "") or "2026" not in T.get("s74", ""): probs.append("s74 date digits")
    if "2026" not in T.get("s76", ""): probs.append("s76 date digits")
    for k in ("s4", "s69"):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in ("s58", "s60", "s62", "s64"):
        if T.get(k, "").endswith(":"): probs.append(f"{k} label without ':'")
    for k in ("s6", "s14", "s30", "s37", "s70"):
        if T.get(k, "").rstrip().endswith("."): probs.append(f"{k} link text must not end with '.'")
    for k in ("s18", "s20"):
        if not T.get(k, "").startswith(","): probs.append(f"{k} must start with ','")
    if not T.get("s72", "").endswith(",") or not T.get("s77", "").endswith(","): probs.append("s72/s77 keep trailing comma")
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
