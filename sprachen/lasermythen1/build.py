import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "all_en"]
KEYS = list(segs) + EXTRA

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))
DATE_SEGS = ["s132"]  # Quellen-Daten (11 Jan 2022 / 10 Jan 2027) landesüblich -> ausgeklammert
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
NAMES = ["FDA", "IPL", "Nd:YAG", "Cochrane", "AAD", "AWMF", "BfS", "Endocrine Society", "NiSV", "Fitzpatrick", "Krasniqi", "Cleveland Clinic", "Dermatology Online Journal", "Haedersdal", "Gøtzsche", "Alster", "StatPearls", "Asmuß", "Weiskopf", "UMID", "BfR", "Rangwala", "Rashid", "Medizin Aktuell", "013-095", "S2k", "CD004684", "NBK507861"]
FIXED = ["s129", "s131", "s133", "s137", "s138", "s139", "s140"]
HEADS = {"s130": "U.S. Food and Drug Administration (FDA): Laser Facts – ", "s132": "AWMF", "s134": "Asmuß M (", "s135": "Asmuß M, Weiskopf D (BfS): Laser, IPL &amp; Co – ", "s136": "American Academy of Dermatology: "}
MUST_CONTAIN = {"s134": "Anwendung optischer Strahlung am Menschen zu kosmetischen Zwecken (", "s132": "013-095", "s135": "UMID 1/2016"}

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
    if "<script" in out or "javascript:" in out.lower(): probs.append("script")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    if out.count("<!-- wp:") != en.count("<!-- wp:"): probs.append("block comments differ")
    ln = nums_wo_dates(out, T)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    if urls != urls_tpl: probs.append(f"urls differ {urls - urls_tpl} {urls_tpl - urls}")
    for cls in ["ma-laser-glance", "ma-laser-glance-h", "ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-badge", "ma-evidence-note", "ma-evidence-h", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<table>", "<tr>", "<th>", "<td>", 'data-level="mittel"', "wp-block-table", "&amp;"] + NAMES:
        if out.count(cls) != en.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    body = re.sub(r'href="[^"]*"', 'href=""', out)
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "Frequently asked", "At a glance", "General information", "Sources</h3>", "Moderate reliability", "How reliable", "Studied in", "Study type", "Duration</b>", "Funding</b>", "per cent", " percent ", "Read more:", "More laser series", "Last updated", "What many people", "What this means for you", "Side effects</h2>", "Hair colour", "Electrolysis</th>", "Continue to Part", "this article)", "Laser myths checked"]:
        if bad in body and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .")): probs.append(f"forbidden/untranslated: {bad!r}")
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
    for k, h in HEADS.items():
        if not T.get(k, "").startswith(h): probs.append(f"{k} must start with '{h}'")
    for k, h in MUST_CONTAIN.items():
        if h not in T.get(k, ""): probs.append(f"{k} must contain '{h}'")
    for k in ("s116", "s119", "s122"):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    if not T.get("s117", "").endswith("·"): probs.append("s117 must end with '·'")
    for k in ("s107", "s109", "s111", "s113"):
        if T.get(k, "").endswith(":"): probs.append(f"{k} label without ':'")
    for k in ("s14", "s16", "s42", "s60", "s69", "s75", "s77", "s91"):
        if T.get(k, "").rstrip().endswith("."): probs.append(f"{k} must not end with '.' (link follows)")
    for k in ("s15", "s17", "s43", "s61", "s70", "s76", "s78", "s92", "s118", "s120", "s121", "s123", "s124", "s125", "s126"):
        if T.get(k, "").rstrip().endswith("."): probs.append(f"{k} link text must not end with '.'")
    for k in ("s127",):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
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
