import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", "Myth check: Do you need to drink 2 litres of water a day?")
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "short_play", "short_note", "short_title"]
KEYS = list(segs) + EXTRA
# Mythos-Check Schwimmen nach dem Essen in derselben Sprache (laut SPRACHEN-PROTOKOLL)
SWIM = dict(tr="https://medizin-aktuell.eu/tr/yemekten-sonra-yuzmek/", es="https://medizin-aktuell.eu/es/nadar-despues-de-comer/", fr="https://medizin-aktuell.eu/fr/nager-apres-manger/", it="https://medizin-aktuell.eu/it/nuotare-dopo-mangiato/", fi="https://medizin-aktuell.eu/fi/uiminen-syomisen-jalkeen/", da="https://medizin-aktuell.eu/da/svomme-efter-maden/", nb="https://medizin-aktuell.eu/nb/svomme-etter-maten/", sv="https://medizin-aktuell.eu/sv/simma-efter-maten/")

def strip_srcdoc(s): return re.sub(r'srcdoc="[^"]*"', '', s)
def tags(s): return Counter(re.findall(r'<(\w+)', strip_srcdoc(s)))
def nums(s):
    s = strip_srcdoc(s)
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<iframe[^>]*>', '', s)
    s = re.sub(r'<figure[^>]*>', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))
# Quellen-Daten (24 Nov 2022, 8 Aug 2002, 9 Mar 2026) werden landesüblich geschrieben -> beim Zahlenvergleich ausgeklammert
DATE_SEGS = ["s52", "s56", "s58"]
def nums_wo_dates(s, T=None):
    if T:
        for k in DATE_SEGS:
            s = s.replace(T[k], "")
    else:
        for k in DATE_SEGS:
            s = s.replace(segs[k], "")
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
NAMES = ["Food and Nutrition Board", "Heinz Valtin", "Valtin", "Dartmouth Medical School", "American Journal of Physiology", "Science", "Yosuke Yamada", "Yamada", "Dale Schoeller", "Wisconsin", "DGE", "Verbraucherzentrale", "YouTube", "Görkem Atalay", "Scientific American"]
FIXED = ["s51", "s53", "s55", "s57", "s59", "s61", "s50", "s54", "s60"]  # Domains + englische Quellentitel unverändert
S52_HEAD = "University of Wisconsin–Madison: Stop counting cups. There’s an ocean of difference in our water needs ("
S56_HEAD = "Dartmouth Medical School: “Drink at Least 8 Glasses of Water a Day” – Really? ("
S58_HEAD = "Verbraucherzentrale: Wie viel sollte man am Tag trinken? ("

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
    out = tpl.replace("[[url_swim]]", SWIM[lang])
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
    if out.count("<!-- wp:") != en.count("<!-- wp:") or out.count("<!-- /wp:") != en.count("<!-- /wp:"): probs.append("block comments differ")
    ln = nums_wo_dates(out, T)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    want = (urls_tpl - {"[[url_swim]]"}) | {SWIM[lang]}
    if urls != want: probs.append(f"urls differ {urls - want} {want - urls}")
    for cls in ["ma-verdict", "ma-kasten", "ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-badge", "ma-evidence-note", "ma-short", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption", "xjBnv5LhppE", 'data-v="teilweise"', 'data-level="mittel"'] + NAMES:
        if strip_srcdoc(out).count(cls) != strip_srcdoc(en).count(cls): probs.append(f"count {cls}: {strip_srcdoc(out).count(cls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "Frequently asked", "At a glance", "Short answer", "Partly true", "Verdict</span>", "Play short", "General information", "Sources</h3>", "Moderate reliability", "How reliable", "Studied in", "Study type", "Duration</b>", "myth check", "Myth check", "percent", "litres", "press release", "as of "]:
        if bad in re.sub(r'href="[^"]*"', 'href=""', out) and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .", "litres", "Verdict</span>")): probs.append(f"forbidden/untranslated: {bad!r}")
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
    if not T.get("s52", "").startswith(S52_HEAD): probs.append("s52 must keep the English title up to '('")
    if not T.get("s56", "").startswith(S56_HEAD): probs.append("s56 must keep the English title up to '('")
    if not T.get("s58", "").startswith(S58_HEAD): probs.append("s58 must keep the German title up to '('")
    for k in ("s4",):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in ("s16", "s19", "s21"):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    if T.get("s27", "").startswith(";") is False and lang != "fr": probs.append("s27 must start with ';'")
    if lang == "fr" and not T.get("s27", "").startswith("\u00a0;"): probs.append("s27 (fr) must start with NBSP + ';'")
    if T.get("s25", "").rstrip().endswith((".", ":")): probs.append("s25 must not end with a full stop (link follows)")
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
