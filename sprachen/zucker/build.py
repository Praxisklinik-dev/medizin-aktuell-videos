import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en"]
KEYS = list(segs) + EXTRA
SPINACH = {"tr": "ispanak-demir-efsanesi", "es": "espinacas-hierro-mito", "fr": "epinards-fer-mythe", "it": "spinaci-ferro-mito",
           "fi": "pinaatti-rauta-myytti", "da": "spinat-jern-myte", "nb": "spinat-jern-myten", "sv": "spenat-jarn-myt"}

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))
# s64/s67 (Datum landesüblich) beim Zahlenvergleich ausgeklammert, separat geprüft
SKIP_SEGS = ["s64", "s67"]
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
NAMES = ["Wolraich", "Feingold", "JAMA", "Hoover", "Milich", "Del-Ponte", "FAO", "Live Science", "PubMed", "UKnowledge", "Halloween", "NEJM", "N Engl J Med", "J Affect Disord", "Kentucky"]
FIXED = ["s54", "s55", "s56", "s57", "s58", "s59", "s63", "s65", "s66", "s68", "s69"]
REFMAP = {"s4": "verdict_label", "s5": "verdict", "s6": "short_b", "s10": "glance_h", "s18": "h_myth", "s21": "h_research", "s26": "h_means",
          "s29": "spinach_title", "s32": "faq_h", "s41": "ev_h", "s42": "ev_badge", "s43": "ev_studied", "s45": "ev_type", "s47": "ev_duration", "s49": "ev_funding",
          "s52": "disclaimer", "s53": "sources_h"}
def adhd(s): return len(re.findall(r'ADHD|TDAH|DEHB|ADHS', s, re.I))

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = load(lang)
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
    if "<script" in out: probs.append("script")
    if "javascript:" in out.lower(): probs.append("js url")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums_wo(out, T)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    for k, yr in (("s64", "2026"), ("s67", "2016")):
        v = T.get(k, "")
        if yr not in v: probs.append(f"{k} needs {yr}")
        if set(re.findall(r'\d+', v)) - {yr, "01", "1", "08", "8"}: probs.append(f"{k} extra numbers {re.findall(r'\d+', v)}")
        if not (v.startswith("(") and v.endswith(")")): probs.append(f"{k} must be in parentheses")
    urls = set(re.findall(r'href="([^"]+)"', out))
    urls_exp = {u.replace("[[url_spinach]]", f"https://medizin-aktuell.eu/{lang}/{SPINACH[lang]}/") for u in urls_tpl}
    if urls != urls_exp: probs.append(f"urls differ {urls - urls_exp} {urls_exp - urls}")
    for cls in ["ma-verdict", "ma-verdict-label", 'data-v="falsch"', "ma-kasten", "ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", 'data-level="hoch"', "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<aside", "<section", "<ul>", "<!-- wp:"] + NAMES:
        if out.count(cls) != en.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    if adhd(out) != adhd(en): probs.append(f"ADHD count {adhd(out)} vs {adhd(en)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)", "Frequently asked", "Short answer", "general information", "Sources</h3>", " percent", "per cent", "At a glance", "Verdict", "Where the myth", "What the research", "What this means", "How reliable", "Studied in", "Study type", "Funding", "as of ", "Myth check", "sugar high", "World Health Organization", "not reported"]:
        if bad in re.sub(r'href="[^"]*"', 'href=""', out) and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .", "Verdict")) and not (lang == "it" and bad == "per cent" and "per cent " not in out and not out.endswith("per cent")): probs.append(f"forbidden/untranslated: {bad!r}")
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
    for k, rk in REFMAP.items():
        if T.get(k) != ref[lang][rk]: probs.append(f"{k} must be ref {rk!r}: {ref[lang][rk]!r}")
    for k in EXTRA:
        if T.get(k) != ref[lang][k]: probs.append(f"{k} must be ref: {ref[lang][k]!r}")
    if not T.get("s6", "").endswith(":"): probs.append("s6 must end with ':'")
    for k in ("s1", "s7", "s11", "s28"):
        if re.search(r'[.:;,]$', T.get(k, "")): probs.append(f"{k} must not end with punctuation")
    for k in ("s2", "s8", "s12"):
        if re.search(r'[.:;,?]$', T.get(k, "")): probs.append(f"{k} link text without punctuation")
    for k in ("s3", "s31", "s33", "s35", "s37", "s39"):
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    if not T.get("s30", "").endswith(":"): probs.append("s30 must end with ':'")
    for k in ("s9", "s13", "s14", "s15", "s16", "s17", "s19", "s20", "s22", "s23", "s24", "s25", "s27", "s34", "s36", "s38", "s40", "s51", "s52"):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    if "WHO" not in T.get("s40", "") and "OMS" not in T.get("s40", "") and "DSÖ" not in T.get("s40", ""): probs.append("s40 needs WHO/OMS/DSÖ")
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
