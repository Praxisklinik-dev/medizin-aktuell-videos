import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "overview_title", "aav_title"]
URLKEYS = ["url_overview", "url_aav"]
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
NAMES = ["siRNA", "ASO", "RISC", "RNase H", "EMA", "Patsnap Synapse", "ASGCT", "Spinraza", "EPAR", "112"]
NAMES_CI = ["patisira", "nusinerse"]
NAMES_ALT = {"DNA": ["DNA", "ADN"], "mRNA": ["mRNA", "ARNm"], "RNA": ["RNA", "ARN"]}
NAMES_ALT_CI = {}
REGEX_CI = {}
FIXED = ["s60", "s62", "s64", "s65", "s66"]
REQ = {"s28": ["-siran", "-rsen"],
       "s59": ["Patsnap Synapse", "What is the difference between therapeutic siRNA and antisense oligonucleotides?", "2025"],
       "s61": ["American Society of Gene and Cell Therapy", "ASGCT", "FDA Approves Patisiran, First-Ever RNA Interference Therapeutic Approved for Clinical Use", "2018"],
       "s63": ["EMA", "Spinraza", "nusinersen", "EPAR"]}
REFMAP = {"s1": "inshort", "s37": "warn_h", "s42": "faq_h", "s55": "note_pattern", "s58": "sources_h", "s51": "more_h", "s56": "also_h"}
Q = ("s26", "s35", "s43", "s45", "s47", "s49")
DOT = ("s2", "s3", "s28", "s30", "s32", "s34", "s36", "s38", "s40", "s41", "s44", "s46", "s48", "s50", "s55", "s59", "s61", "s63", "s65")
COLON = ("s1", "s27", "s29", "s31", "s33", "s56")
COMMA = ()
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + COMMA)
HEAD = ("s4", "s5", "s6", "s7", "s8", "s11", "s14", "s17", "s20", "s23", "s37", "s42", "s51", "s58")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", "Structure", "interference"), "da": ("Structure",), "nb": (), "sv": (), "es": ("Structure",), "it": ("splicing",), "fi": (), "tr": ()}
EN_FRAG = ["In short", "The comparison", "Feature", "Structure", "How it works", "Typical aim", "How it is given", "Examples", "Changes the genome",
           "How can I tell", "The ending", "Where it acts", "Aim of", "Patient leaflet", "What do they have", "When to see",
           "If you", "After treatment", "Call 112", "Frequently asked", "Is siRNA", "What is the difference", "How often", "Do siRNA",
           "More on this topic", "General information", "As of December", "Also of interest", "Sources", "Amyloidosis in", "muscular dystrophy",
           "Gene therapy or splicing", "Three routes", " the ", " and ", " with ", "building blocks", "blueprint", "spinal fluid", "nerves and muscles",
           "specialist centre", "breathlessness", "dark urine", "interference", "splicing", "self-pay", "second opinion", "clinical trial",
           "(UK)", "999", "116 117", "[[", "]]", "  ", " .", " ,", " ;", "..", "Medizinisch geprüft", "ärztlich verantwortet",
           "German version", "in German", "(German)", "(English)", "in English", "Deutschland", "Germany", "Gene carriers compared", "an overview",
           "European Medicines Agency", "May 2025", "August 2018"]

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

ok_all = True
meta = {}
en_nums = nums(en)
en_nh = re.sub(r'href="[^"]*"', '', en)
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = load(lang)
    T = dict(m.T)
    R = ref[lang]
    probs = []
    missing = [k for k in KEYS if k not in T]
    extra = [k for k in T if k not in KEYS]
    if missing: probs.append(f"missing keys {missing}")
    if extra: probs.append(f"extra keys {extra}")
    base = tpl
    for uk in URLKEYS: base = base.replace(f"[[{uk}]]", R[uk])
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
    for cls in ["ma-warn", "ma-warn-h", "ma-warn-112", "ma-faq", "ma-faq-h", "ma-hub-link", "ma-kasten", "wp-block-table",
                "<details>", "<summary>", "<h2>", "<h3>", "<strong>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", "<table>", "<tr>", "<td", "<th>", "<thead>", "<tbody>", "<figure", "<div"]:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    out_nh = re.sub(r'href="[^"]*"', '', out)
    # same-language link titles come from ref and may contain names (CRISPR etc.) → compare on text without those titles
    out_cmp = out_nh
    en_cmp = en_nh
    for k in EXTRA: out_cmp = out_cmp.replace(R[k], "")
    for s in ["Gene therapy and gene editing in 2026: an overview", "AAV or lentivirus? Gene carriers compared"]:
        en_cmp = en_cmp.replace(s, "")
    for nm in NAMES:
        if out_cmp.count(nm) != en_cmp.count(nm): probs.append(f"count {nm}: {out_cmp.count(nm)} vs {en_cmp.count(nm)}")
    for nm in NAMES_CI:
        if out_cmp.lower().count(nm) != en_cmp.lower().count(nm): probs.append(f"count {nm} (ci): {out_cmp.lower().count(nm)} vs {en_cmp.lower().count(nm)}")
    for nm, alts in NAMES_ALT.items():
        c = sum(len(re.findall(r'\b' + a + r'\b', out_cmp)) for a in alts); e = len(re.findall(r'\b' + nm + r'\b', en_cmp))
        if c != e: probs.append(f"count {nm}/{alts}: {c} vs {e}")
    for nm, alts in NAMES_ALT_CI.items():
        c = sum(out_cmp.lower().count(a) for a in alts); e = en_cmp.lower().count(nm)
        if c != e: probs.append(f"count {nm}/{alts} (ci): {c} vs {e}")
    for nm, rx in REGEX_CI.items():
        c = len(re.findall(rx, out_cmp, re.I)); e = len(re.findall(rx, en_cmp, re.I))
        if c != e: probs.append(f"count {nm} (ci): {c} vs {e}")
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
    if not ("siRNA" in m.TITLE and re.search(r'antisen', m.TITLE, re.I)): probs.append("TITLE must contain siRNA and antisens…")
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
    if T.get("s41", "").count("112") != 1: probs.append("s41 needs 112 once")
    if lang == "nb" and "113" not in T.get("s41", ""): probs.append("nb: s41 needs 113")
    if not T.get("s44", "").startswith(R["no_word"] + "."): probs.append(f"s44 must start with {R['no_word']}.")
    if not T.get("s50", "").startswith(R["no_word"] + "."): probs.append(f"s50 must start with {R['no_word']}.")
    if T.get("s24") != R["no_word"] or T.get("s25") != R["no_word"]: probs.append(f"s24/s25 must be {R['no_word']}")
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
