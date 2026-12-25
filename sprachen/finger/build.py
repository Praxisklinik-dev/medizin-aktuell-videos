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
SLUGS = {"tr": "parmak-citlatmak-kireclenme-yapar-mi", "es": "crujir-los-dedos-artrosis", "fr": "faire-craquer-ses-doigts-arthrose", "it": "scrocchiare-le-dita-artrosi",
         "fi": "sormien-naksuttelu-nivelrikko", "da": "knaekke-fingre-slidgigt", "nb": "knekke-fingrene-artrose", "sv": "knacka-fingrarna-artros"}

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))
# s53/s57 (Datum landesüblich) beim Zahlenvergleich ausgeklammert, separat geprüft
SKIP_SEGS = ["s53", "s57"]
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
NAMES = ["Kawchuk", "Alberta", "PLOS ONE", "deWeber", "Unger", "Barmer", "Scientific American", "Journal of the American Board of Family Medicine",
         "Uniformed Services University", "Arthritis &amp; Rheumatism", "Olszewski", "Ortolano", "Gregory", "Kevin", "Donald", "Pull my finger", "Crack Research", "Mit den Fingern knacken"]
FIXED = ["s49", "s50", "s51", "s52", "s54", "s56", "s58"]
REFMAP = {"s2": "verdict_label", "s3": "verdict", "s4": "short_b", "s6": "glance_h", "s11": "h_myth", "s13": "h_research", "s22": "h_means",
          "s29": "faq_h", "s36": "ev_h", "s37": "ev_badge", "s38": "ev_studied", "s40": "ev_type", "s42": "ev_duration", "s44": "ev_funding",
          "s47": "disclaimer", "s48": "sources_h"}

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
    for k, yrs in (("s53", {"15", "2015"}), ("s57", {"2026"})):
        v = T.get(k, "")
        if set(re.findall(r'\d+', v)) != yrs: probs.append(f"{k} numbers must be exactly {yrs}: {re.findall(r'\d+', v)}")
        if not v.endswith(")."): probs.append(f"{k} must end with ').'")
    if not T.get("s55", "").endswith(")."): probs.append("s55 must end with ').'")
    for k in ("s53", "s55", "s57"):
        if ":" not in T.get(k, ""): probs.append(f"{k} needs 'Name:'")
    urls = set(re.findall(r'href="([^"]+)"', out))
    urls_exp = {u.replace("[[url_spinach]]", f"https://medizin-aktuell.eu/{lang}/{SPINACH[lang]}/") for u in urls_tpl}
    if urls != urls_exp: probs.append(f"urls differ {urls - urls_exp} {urls_exp - urls}")
    for cls in ["ma-verdict", "ma-verdict-label", 'data-v="falsch"', "ma-kasten", "ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", 'data-level="niedrig"', "<details>", "<summary>", "<h2", "<h3", "<li>", "<strong>", "<b>", "<em>", "<aside", "<section", "<ul", "<!-- wp:"] + NAMES:
        if out.count(cls) != en.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)", "Frequently asked", "In short", "general information", "Sources</h3>", " percent", "per cent", "At a glance", "Verdict", "Where the myth", "What the research", "What this means", "How reliable", "Studied in", "Study type", "Funding", "as of ", "Myth check", "myth check", "knuckle", "Medical Quiz", "Low reliability", "self-experiment", "osteoarthritis", "grip strength", "Dr. med.", " & "]:
        if bad in chk and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .", "Verdict")) and not (lang == "it" and bad == "per cent" and "per cent " not in out and not out.endswith("per cent")) and not (bad == "knuckle" and chk.count(bad) == 2) and not (bad == "self-experiment" and chk.count(bad) == 1):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != SLUGS[lang]: probs.append(f"slug must be {SLUGS[lang]}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE.startswith(ref[lang]["title_pattern"].split(":")[0] + ":") and not (lang == "fr" and m.TITLE.startswith("Vrai ou faux")): probs.append("TITLE must start with series name like title_pattern")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k, rk in REFMAP.items():
        if T.get(k) != ref[lang][rk]: probs.append(f"{k} must be ref {rk!r}: {ref[lang][rk]!r}")
    for k in EXTRA:
        if T.get(k) != ref[lang][k]: probs.append(f"{k} must be ref: {ref[lang][k]!r}")
    for k in ("s14", "s16", "s18", "s20"):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in ("s23", "s25", "s27"):
        if re.search(r'[.:;,]$', T.get(k, "")) and not (lang == "tr" and k == "s23" and T[k].endswith(":")): probs.append(f"{k} must not end with punctuation")
    for k in ("s24", "s26", "s28"):
        if re.search(r'[.:;,?]$', T.get(k, "")): probs.append(f"{k} link text without punctuation")
    for k in ("s1", "s30", "s32", "s34"):
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in ("s5", "s7", "s8", "s9", "s10", "s12", "s15", "s17", "s19", "s21", "s31", "s33", "s35", "s46"):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in ("s39", "s41", "s43", "s45"):
        if re.search(r'[.]$', T.get(k, "")): probs.append(f"{k} must not end with '.'")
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
