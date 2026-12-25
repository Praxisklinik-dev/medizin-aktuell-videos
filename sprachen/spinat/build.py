import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", "Myth check: Does spinach contain a lot of iron?")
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
# s13 (19th century -> ggf. 1800-tallet) beim Zahlenvergleich ausgeklammert, separat geprüft
SKIP_SEGS = ["s13"]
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
NAMES = ["Mike Sutton", "Popeye", "NIH", "DGE", "Office of Dietary Supplements", "National Institutes of Health", "McGill University", "Office for Science and Society", "Joe Schwarcz", "YouTube", "Görkem Atalay", "Fact Sheet for Health Professionals", "Setting the facts straight about iron in spinach"]
FIXED = ["s42", "s46", "s47"]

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
    ln = nums_wo(out, T)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    s13 = T.get("s13", "")
    if not ("19" in s13 or "1800" in s13 or "XIX" in s13): probs.append("s13 needs 19th century (19, 1800 or XIX)")
    if set(re.findall(r'\d+', s13)) - {"19", "1800"}: probs.append(f"s13 extra numbers {re.findall(r'\d+', s13)}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    if urls != urls_tpl: probs.append(f"urls differ {urls - urls_tpl} {urls_tpl - urls}")
    for cls in ["ma-verdict", "ma-verdict-label", 'data-v="teilweise"', "ma-kasten", "ma-faq", "ma-faq-h", "ma-short", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption", "fl_CfCA9-NI", "youtube-nocookie", "<aside", "<section", "<ul>"] + NAMES:
        if strip_srcdoc(out).count(cls) != strip_srcdoc(en).count(cls): probs.append(f"count {cls}: {strip_srcdoc(out).count(cls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)", "Frequently asked", "In short", "Play short", "general information", "Sources</h3>", " percent", "per cent", "At a glance", "Verdict", "Partly true", "Where the myth", "What the research", "What this means", "accessed", "Read more"]:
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
    if "(DGE)" not in T.get("s44", ""): probs.append("s44 must contain (DGE)")
    if not T.get("s4", "").endswith(":"): probs.append("s4 must end with ':'")
    if not T.get("s28", "").endswith(":"): probs.append("s28 must end with ':'")
    for k in ("s24", "s26"):
        if re.search(r'[.:;,]$', T.get(k, "")): probs.append(f"{k} must not end with punctuation")
    for k in ("s25", "s27"):
        if re.search(r'[.:;,]$', T.get(k, "")): probs.append(f"{k} link text without punctuation")
    for k in ("s43", "s45", "s47"):
        v = T.get(k, "")
        if not (v.startswith("(") and v.endswith(")")): probs.append(f"{k} must be in parentheses")
    if "2026" not in T.get("s43", "") or "2026" not in T.get("s45", ""): probs.append("s43/s45 need 2026")
    if T.get("s40", "").count("Görkem Atalay") != 1: probs.append("s40 needs Görkem Atalay once")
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
