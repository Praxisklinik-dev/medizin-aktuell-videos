import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
EN_TITLE = "Myth check: Does vitamin C prevent colds?"
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", EN_TITLE)
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "short_play", "short_note", "short_title"]
KEYS = list(segs) + EXTRA
SPINACH = {"tr": "ispanak-demir-efsanesi", "es": "espinacas-hierro-mito", "fr": "epinards-fer-mythe", "it": "spinaci-ferro-mito",
           "fi": "pinaatti-rauta-myytti", "da": "spinat-jern-myte", "nb": "spinat-jern-myten", "sv": "spenat-jarn-myt"}

def strip_srcdoc(s): return re.sub(r'srcdoc="[^"]*"', '', s)
def tags(s): return Counter(re.findall(r'<(\w+)', strip_srcdoc(s)))
def nums(s):
    s = strip_srcdoc(s)
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<iframe[^>]*>', '', s)
    s = re.sub(r'<figure[^>]*>', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))
# s64 (Datum "23 Sept 2020" landesüblich) beim Zahlenvergleich ausgeklammert, separat geprüft
SKIP_SEGS = ["s64"]
def nums_wo(s, T=None):
    for k in SKIP_SEGS:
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
en_nums = nums_wo(en)
urls_tpl = set(re.findall(r'href="([^"]+)"', tpl))
NAMES = ["Linus Pauling", "Cochrane", "Hemilä", "Chalker", "IQWiG", "DGE", "Oregon State University", "Linus Pauling Institute",
         "Australian National University", "Harvard Health Publishing", "Techniker Krankenkasse", "YouTube", "Görkem Atalay",
         "Vitamin C and the Common Cold", "Nobel", "CD000980", "Special Collections", "Molecular Disease and Orthomolecular Medicine"]
FIXED = ["s62", "s68", "s70", "s72"]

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
    out = tpl.replace("[[url_spinach]]", f"https://medizin-aktuell.eu/{lang}/{SPINACH[lang]}/")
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
    ln = nums_wo(out, T)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    s64 = T.get("s64", "")
    if not ("23" in s64 and "2020" in s64): probs.append("s64 needs 23 and 2020")
    if set(re.findall(r'\d+', s64)) - {"23", "2020", "09", "9"}: probs.append(f"s64 extra numbers {re.findall(r'\d+', s64)}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    urls_exp = {u.replace("[[url_spinach]]", f"https://medizin-aktuell.eu/{lang}/{SPINACH[lang]}/") for u in urls_tpl}
    if urls != urls_exp: probs.append(f"urls differ {urls - urls_exp} {urls_exp - urls}")
    for cls in ["ma-verdict", "ma-verdict-label", 'data-v="teilweise"', "ma-kasten", "ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", 'data-level="hoch"', "ma-short", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption", "RUaQAEdM-EQ", "youtube-nocookie", "<aside", "<section", "<ul>", "<!-- wp:"] + NAMES:
        if strip_srcdoc(out).count(cls) != strip_srcdoc(en).count(cls): probs.append(f"count {cls}: {strip_srcdoc(out).count(cls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)", "Frequently asked", "Short answer", "Play short", "general information", "Sources</h3>", " percent", "per cent", "At a glance", "Verdict", "Partly true", "Where the myth", "What the research", "What this means", "Read more", "How reliable", "Studied in", "Study type", "Funding", "as of "]:
        if bad in re.sub(r'href="[^"]*"', 'href=""', out) and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .", "Verdict")): probs.append(f"forbidden/untranslated: {bad!r}")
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
    if not T.get("s64", "").startswith("Techniker Krankenkasse / IQWiG: Erkältungen – Hält Vitamin C gesund?"): probs.append("s64 must keep the German title")
    if "(DGE)" not in T.get("s66", ""): probs.append("s66 must contain (DGE)")
    if "(DGE)" not in T.get("s29", "") or "(DGE)" not in T.get("s41", ""): probs.append("s29/s41 must contain (DGE)")
    if "(IQWiG)" not in T.get("s23", ""): probs.append("s23 must contain (IQWiG)")
    for k in ("s8",):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in ("s20", "s22", "s24", "s26"):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in ("s1", "s3", "s29", "s31", "s33", "s35"):
        if re.search(r'[.:;,]$', T.get(k, "")): probs.append(f"{k} must not end with punctuation")
    for k in ("s2", "s4", "s30", "s36"):
        if re.search(r'[.:;,?]$', T.get(k, "")): probs.append(f"{k} link text without punctuation")
    for k in ("s32", "s34"):
        if "?" not in T.get(k, ""): probs.append(f"{k} must be a question")
    if not T.get("s5", "").endswith("?"): probs.append("s5 must end with ?")
    if T.get("s60", "").count("Görkem Atalay") != 1: probs.append("s60 needs Görkem Atalay once")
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
