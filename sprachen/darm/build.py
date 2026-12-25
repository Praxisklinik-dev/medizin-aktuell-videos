import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", "Does AI find more polyps? – Medizin Aktuell")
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
# Quellen-Daten (17.09.2025, 20 March 2025) landesüblich -> beim Zahlenvergleich ausgeklammert
DATE_SEGS = ["s64", "s71"]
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
NAMES = ["CADe", "ADR", "Hassan", "Lancet Gastroenterology", "ESGE", "BMJ", "AGA", "Budzyń", "G-BA", "YouTube", "Gastroenterology", "Endoscopy 20", "European Commission", "Japan Society for the Promotion of Science", "Medizin Aktuell"]
FIXED = ["s63", "s65", "s68", "s69", "s70"]  # englische Quellentitel unverändert
S62_HEAD = "HMP Global: AI Exposure May Reduce Polyp Detection Skills of Endoscopists ("
S64_HEAD = "American College of Gastroenterology, Evidence-Based GI: "
S71_HEAD = "News-Medical: AGA issues new recommendations on AI-assisted colonoscopy technology ("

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
    if out.count("<!-- wp:") != en.count("<!-- wp:"): probs.append("block comments differ")
    ln = nums_wo_dates(out, T)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    if urls != urls_tpl: probs.append(f"urls differ {urls - urls_tpl} {urls_tpl - urls}")
    for cls in ["ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-badge", "ma-evidence-note", "ma-evidence-h", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "kZAH1l_UHTk", 'data-level="mittel"', "youtube-nocookie"] + NAMES:
        if strip_srcdoc(out).count(cls) != strip_srcdoc(en).count(cls): probs.append(f"count {cls}: {strip_srcdoc(out).count(cls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "Frequently asked", "In brief", "Play Short", "General information", "Sources</h3>", "Moderate reliability", "How reliable", "Studied in", "Study type", "Duration</b>", "Funding</b>", "per cent", " percent ", "percentage", "Watch on", "Subscribe to", "Video on this", "More on this", "Conclusion</h2>", "Note:", "As of"]:
        if bad in re.sub(r'href="[^"]*"', 'href=""', out) and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .", "Conclusion</h2>")): probs.append(f"forbidden/untranslated: {bad!r}")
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
    if not T.get("s62", "").startswith(S62_HEAD): probs.append("s62 must keep the English title up to '('")
    if not T.get("s64", "").startswith(S64_HEAD): probs.append("s64 must keep the English head")
    if not T.get("s71", "").startswith(S71_HEAD): probs.append("s71 must keep the English title up to '('")
    for k in ("s2", "s15", "s17", "s19", "s33", "s29"):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    if T.get("s10", "").endswith("."): probs.append("s10 must not end with '.' (bold 'without' follows)")
    if T.get("s11", "") == "": probs.append("s11")
    for k in ("s30", "s34"):
        if T.get(k, "").rstrip().endswith("."): probs.append(f"{k} link text must not end with '.'")
    for k in ("s37", "s39", "s41", "s43"):
        if T.get(k, "").endswith(":"): probs.append(f"{k} label without ':'")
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
