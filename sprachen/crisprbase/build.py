import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "overview_title", "prime_title"]
KEYS = list(segs) + EXTRA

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
NAMES = ["CRISPR-Cas9", "Cas9", "Casgevy", "EMA", "Komor", "Nature", "Children’s Hospital of Philadelphia", "National Institutes of Health (NIH)", "EPAR", "112"]
NAMES_CI = ["autotem", "crispr"]
PAIR = {"DNA": "ADN", "RNA": "ARN"}
FIXED = ["s61", "s62", "s64", "s66", "s68"]
REQ = {"s63": ["Casgevy", "EPAR", "EMA"],
       "s65": ["Children’s Hospital of Philadelphia", "World’s first patient treated with personalized CRISPR gene editing therapy", "2025"],
       "s67": ["National Institutes of Health (NIH)", "Infant with rare, incurable disease is first to successfully receive personalized gene therapy treatment", "2025"]}
REFMAP = {"s1": "inshort", "s39": "warn_h", "s44": "faq_h", "s58": "note_pattern", "s60": "sources_h"}
Q = ("s11", "s29", "s34", "s45", "s47", "s49", "s51", "s57")
DOT = ("s2", "s3", "s31", "s33", "s35", "s37", "s38", "s43", "s46", "s48", "s50", "s52", "s58", "s61", "s63", "s65", "s67")
COLON = ("s1", "s30", "s32", "s36", "s59")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s4", "s39", "s44", "s53", "s60", "s5", "s6", "s7", "s8", "s14", "s17", "s20", "s23", "s26")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources",), "da": (), "nb": (), "sv": (), "es": ("No –",), "it": ("No –",), "fi": (), "tr": ()}
EN_FRAG = ["In short", "Feature", "Basic principle", "What is changed", "Double-strand", "Typical idea", "How it is given", "Status in Europe", "Open questions",
           "How can I tell", "Keyword", "Where does treatment", "Check the authorisation", "For both methods", "When to see", "If you", "After a gene", "Call 112",
           "Frequently asked", "Is base editing", "Is there already", "Is the edited", "More on this topic", "Beyond the gene scissors", "in the medical encyclopedia",
           "Gene therapy or cell therapy", "General information", "Last updated", "Also of interest", "Sources", " the ", " and ", " with ", "gene scissors", "sickle cell",
           "blood stem cells", "lipid nanoparticles", "the liver", "in trials", "Clinical trials", "switched off", "rewritten", "satnav", "specialist centre",
           "genetic counselling", "self-payment", "chills", "shortness of breath", "heavy bleeding", "eggs or sperm", "Yes", "No –", "guide RNA", "target site",
           "(UK)", "999", "116 117", "[[", "]]", "  ", " .", " ,", " ;", "..", "Medizinisch geprüft", "ärztlich verantwortet", "German version", "in German", "(German)",
           "(English)", "in English", "Deutschland", "Germany", "long-term", "authorisation", "treatment", "whether", "metabolic disorders", "point mutations", "key difference"]

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

ok_all = True
meta = {}
en_nums = nums(en)
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = load(lang)
    T = dict(m.T)
    R = ref[lang]
    probs = []
    missing = [k for k in KEYS if k not in T]
    extra = [k for k in T if k not in KEYS]
    if missing: probs.append(f"missing keys {missing}")
    if extra: probs.append(f"extra keys {extra}")
    base = tpl.replace("[[url_overview]]", R["url_overview"]).replace("[[url_prime]]", R["url_prime"])
    out = base
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if re.search(r'<script', out, re.I) or "javascript:" in out.lower(): probs.append("script")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    exp_n = Counter(en_nums)
    if lang == "nb": exp_n["113"] += 1
    if ln != exp_n: probs.append(f"nums differ: extra {ln - exp_n} missing {exp_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-warn", "ma-warn-h", "ma-warn-112", "ma-faq", "ma-faq-h", "ma-hub-link", "wp-block-table",
                "<details>", "<summary>", "<h2>", "<h3>", "<strong>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", "<table>", "<tr>", "<td", "<th>", "<thead>", "<tbody>", "<figure"]:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    for nm in NAMES:
        if out.count(nm) != en.count(nm): probs.append(f"count {nm}: {out.count(nm)} vs {en.count(nm)}")
    out_nh = re.sub(r'href="[^"]*"', '', out).lower(); en_nh = re.sub(r'href="[^"]*"', '', en).lower()
    for nm in NAMES_CI:
        if out_nh.count(nm) != en_nh.count(nm): probs.append(f"count {nm} (ci): {out_nh.count(nm)} vs {en_nh.count(nm)}")
    for nm, alt in PAIR.items():
        c = len(re.findall(r'\b' + nm + r'\b', out)) + len(re.findall(r'\b' + alt + r'\b', out))
        e = len(re.findall(r'\b' + nm + r'\b', en))
        if c != e: probs.append(f"count {nm}/{alt}: {c} vs {e}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|h3|em|b|div|span|table|thead|tbody|tr|td|th|figure)[^>]*>', '', chk)
    for k in FIXED: chk = chk.replace(segs[k], "§")
    for k, reqs in REQ.items():
        for r in reqs:
            if r not in T.get(k, ""): probs.append(f"{k} must contain {r!r}")
    for r in sorted({r for rs in REQ.values() for r in rs}, key=len, reverse=True): chk = chk.replace(r, "§")
    for nm in sorted(NAMES, key=len, reverse=True): chk = chk.replace(nm, "§")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 90 or "<" in m.TITLE: probs.append("TITLE (<= 90 chars)")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k, rk in REFMAP.items():
        if T.get(k) != R[rk]: probs.append(f"{k} must be ref {rk!r}: {R[rk]!r}")
    for k in EXTRA:
        if T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
    for k in Q:
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in DOT:
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in COLON:
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if T.get("s43", "").count("112") != 1: probs.append("s43 needs 112 once")
    if lang == "nb" and "113" not in T.get("s43", ""): probs.append("nb: s43 needs 113")
    path = f"{HERE}/{lang}.html"
    open(path, "w", encoding="utf-8").write(out)
    sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
    meta[lang] = dict(title=m.TITLE, seo_title=m.SEO_TITLE, seo_desc=m.SEO_DESC, focus=m.FOCUS, slug=m.SLUG, sha=sha, path=path, bytes=len(out.encode("utf-8")))
    status = "OK" if not probs else "PROBLEM " + "; ".join(probs)
    ok_all &= not probs
    print(f"{lang}: {status}  bytes={len(out.encode('utf-8'))} title={len(m.SEO_TITLE)} desc={len(m.SEO_DESC)}")
if not sys.argv[1:]:
    json.dump(meta, open(f"{HERE}/meta.json", "w"), ensure_ascii=False, indent=1)
print("ALL OK" if ok_all else "FIX NEEDED")
