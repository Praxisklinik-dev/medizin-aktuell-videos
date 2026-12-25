import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", "The first laser treatment on a human – New York, 1961")
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "all_en", "short_play", "short_note", "short_title"]
KEYS = list(segs) + EXTRA

def strip_srcdoc(s): return re.sub(r'srcdoc="[^"]*"', '', s)
def tags(s): return Counter(re.findall(r'<(\w+)', strip_srcdoc(s)))
def nums(s):
    s = strip_srcdoc(s)
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<iframe[^>]*>', '', s)
    s = re.sub(r'<figure[^>]*>', '', s)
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
urls_en = set(re.findall(r'href="([^"]+)"', tpl))
NAMES = ["Milton Zaret", "Leon Goldman", "Goldman", "Gerhard Meyer-Schwickerath", "Charles J. Campbell", "Edward S. Harkness Eye Institute", "Columbia-Presbyterian Medical Center", "American Optical", "Charles Koester", "Journal of Investigative Dermatology", "JAMA", "Dermatology Hall of Fame", "American Society for Laser Medicine and Surgery", "William Bridges", "Hughes Research Laboratories", "Francis L'Esperance", "Bell Laboratories", "C. Kumar N. Patel", "M. Stuart Strong", "Geza Jako", "Joseph Geusic", "Danièle Aron-Rosa", "Diabetic Retinopathy Study", "DRS", "National Eye Institute", "Nd:YAG", "CO2", "Cincinnati", "New York", "Boston", "Science", "YouTube"]
FIXED = ["s67", "s68", "s69", "s70", "s71", "s73", "s74", "s75", "s76", "s77", "s79"]  # Quellentitel unverändert (englisch)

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
    for ie in (T.get("in_en", ""), T.get("all_en", "")):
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
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    if urls != urls_en: probs.append(f"urls differ {urls - urls_en} {urls_en - urls}")
    for cls in ["ma-faq", "ma-faq-h", "ma-laser-glance", "ma-laser-glance-h", "ma-short", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption", "9MfWAF1seOU"] + NAMES:
        tcls = "Nueva York" if (lang == "es" and cls == "New York") else cls
        if strip_srcdoc(out).count(tcls) != strip_srcdoc(en).count(cls): probs.append(f"count {tcls}: {strip_srcdoc(out).count(tcls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "(German)", "(English)", "Frequently asked", "At a glance", "Did you know", "per cent", "Play Short", "Read more", "this article)", "General information", "Series \"", "in German", "AI-generated", "Sources</h3>", "Laser eye surgery</a>", "How lasers work</a>", "Vascular laser</a>", "diabetic retinopathy</a>"]:
        if bad in out and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .")): probs.append(f"forbidden/untranslated: {bad!r}")
    if "Görkem Atalay" in out: probs.append("name added")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    if m.LANG != lang: probs.append("LANG")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(): probs.append(f"whitespace around {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    if T.get("s13") != T.get("s19") or T.get("s13") != T.get("s30"): probs.append("s13/s19/s30 (Did you know?) must be identical")
    if T.get("s25") != T.get("s61"): probs.append("s25/s61 (Laser eye surgery) must be identical")
    if T.get("s41") != T.get("s63"): probs.append("s41/s63 (How lasers work) must be identical")
    if T.get("s43") != T.get("s62"): probs.append("s43/s62 (Vascular laser) must be identical")
    if not T.get("s57", "").startswith("· ") or not T.get("s57", "").endswith(" ·"): probs.append("s57 must start with '· ' and end with ' ·'")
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
