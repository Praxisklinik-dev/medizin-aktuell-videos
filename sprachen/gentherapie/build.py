import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "see_also", "longevity", "in_en", "all_en", "cmp_intro"]
KEYS = list(segs) + EXTRA
EN_URL = "https://medizin-aktuell.eu/en/gene-therapy-gene-editing-overview/"
DE_URL = "https://medizin-aktuell.eu/gentherapie-gen-editing-ueberblick/"

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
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
urls_en = set(re.findall(r'href="([^"]+)"', tpl))
NAMES = ["Casgevy", "Hemgenix", "CRISPR", "Cas9", "AAV", "Luxturna", "Zolgensma", "Itvisma", "Libmeldy", "Strimvelis", "Waskyra", "Vyjuvek", "Kymriah", "Yescarta", "Carvykti", "Imlygic", "Adstiladrin", "Lonvo-z", "CTX310", "KJ", "Klotho", "vfa", "Paul-Ehrlich-Institut", "EMA", "FDA", "RPE65", "ADA-SCID", "Wiskott-Aldrich", "ClinicalTrials.gov", "mRNA", "siRNA", "CAR-T", "LDL", "ATMP", "ESchG", "EPAR", "Charité"]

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
            out = out.replace(ie + " ,", ie + ",").replace(ie + " .", ie + ".").replace(ie + " :", ie + ":")
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if re.search(r'<script', out, re.I): probs.append("script")
    if "javascript:" in out.lower(): probs.append("js url")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    if urls != urls_en: probs.append(f"urls differ {urls - urls_en} {urls_en - urls}")
    for cls in ["ma-kasten", "ma-faq", "ma-hub-link", "wp-block-table", "<details>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<td>", "<th>", "<tr>"] + NAMES:
        if out.count(cls) != en.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " :", "..", "in English", "(German)", "Frequently asked", "At a glance", "In short", "Sources</h3>", "per cent", "United Kingdom", "MHRA"]:
        if bad in out and not (bad == "Sources</h3>" and lang == "fr"): probs.append(f"forbidden/untranslated: {bad!r}")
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
    for k in ["s144", "s146", "s148", "s136", "s134"]:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k]}'")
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
