import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "overview_title", "sirna_title", "aav_title"]
URLKEYS = ["url_overview", "url_sirna", "url_aav"]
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
NAMES = ["SMN1", "SMN2", "AAV9", "STR1VE-EU", "IQWiG", "G-BA", "DocCheck News", "MMW", "Müller T.", "Fortschritte der Medizin",
         "Wirksame Therapien gegen spinale Muskelatrophie", "5q"]
NAMES_CI = ["abeparvove", "nusinerse", "risdipla"]
NAMES_ALT = {"DNA": ["DNA", "ADN"], "SMN": ["SMN"], "SMA": ["SMA", "AME", "ASI"], "EU": ["EU", "UE", "AB"]}
FIXED = ["s52", "s54", "s56", "s58"]
REQ = {"s23": ["STR1VE-EU", "31", "32", "97", "14", "26"],
       "s34": ["IQWiG", "G-BA", "2021"],
       "s51": ["G-BA"],
       "s53": ["DocCheck News", "28", "2022"],
       "s55": ["DocCheck News", "IQWiG", "20", "2021"],
       "s57": ["Müller T.", "Wirksame Therapien gegen spinale Muskelatrophie", "MMW – Fortschritte der Medizin 2022;164(S4):47"]}
REFMAP = {"s1": "inshort", "s37": "faq_h", "s46": "more_h", "s48": "also_h", "s50": "sources_h"}
Q = ("s28", "s38", "s40", "s42", "s44")
DOT = ("s2", "s3", "s29", "s30", "s31", "s32", "s33", "s34", "s35", "s36", "s39", "s41", "s43", "s45", "s47", "s51", "s53", "s55", "s57")
COLON = ("s1", "s48")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s4", "s5", "s6", "s7", "s8", "s11", "s14", "s17", "s19", "s22", "s25", "s37", "s46", "s50")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", "Evidence", "splicing"), "da": (), "nb": (), "sv": (), "es": ("Evidence",), "it": ("splicing", "Evidence"), "fi": (), "tr": ()}
EN_FRAG = ["In short", "spinal muscular atrophy", "working SMN1", "Gene therapy with", "nerve cells", "splicing modifiers", "back-up gene",
           "Feature", "How it works", "How it is given", "Length of treatment", "Available in the EU", "Typical use", "Evidence", "Main risks",
           "What does this mean", "Time is the key", "matters too", "Direct comparisons", "One-off", "Frequently asked", "Does gene therapy",
           "Why does", "What is the difference", "Is there newborn", "More on this topic", "General information", "Last updated",
           "Also of interest", "Sources", "Why one route", "Federal Joint Committee", "routine practice", "what stops the wasting",
           "a race between drugs", "Effective therapies", " the ", " and ", " with ", " of the ", "breathing support", "natural course",
           "marketing authorisation", "benefit assessment", "real-world data", "specialist", "(UK)", "999", "116 117", "[[", "]]", "  ",
           " .", " ,", " ;", "..", "Medizinisch geprüft", "ärztlich verantwortet", "German version", "in German", "(German)", "(English)",
           "in English", "Deutschland", "Germany", "Institute for Quality", "Health Care", "September 2022", "August 2021", "an overview",
           "vectors compared", "splicing modifier", "splicing", "spliced"]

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
    if ln != exp_n: probs.append(f"nums differ: extra {ln - exp_n} missing {exp_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-faq", "ma-faq-h", "ma-hub-link", "wp-block-table",
                "<details>", "<summary>", "<h2>", "<h3>", "<strong>", "<em>", "<section", "<ul>", "<li>", "<a ", "<table>", "<tr>", "<td", "<th>", "<thead>", "<tbody>", "<figure"]:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    out_nh = re.sub(r'href="[^"]*"', '', out)
    out_cmp = out_nh
    en_cmp = en_nh
    for k in EXTRA: out_cmp = out_cmp.replace(R[k], "")
    for s in ["Gene therapy and gene editing in 2026: an overview", "siRNA or antisense oligonucleotide?", "AAV or lentivirus? Gene therapy vectors compared"]:
        en_cmp = en_cmp.replace(s, "")
    for nm in NAMES:
        if out_cmp.count(nm) != en_cmp.count(nm): probs.append(f"count {nm}: {out_cmp.count(nm)} vs {en_cmp.count(nm)}")
    for nm in NAMES_CI:
        if out_cmp.lower().count(nm) != en_cmp.lower().count(nm): probs.append(f"count {nm} (ci): {out_cmp.lower().count(nm)} vs {en_cmp.lower().count(nm)}")
    for nm, alts in NAMES_ALT.items():
        c = sum(len(re.findall(r'\b' + a + r'\b', out_cmp)) for a in alts); e = len(re.findall(r'\b' + nm + r'\b', en_cmp))
        if c != e: probs.append(f"count {nm}/{alts}: {c} vs {e}")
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
    if m.TITLE != R["title"]: probs.append(f"TITLE must be ref title: {R['title']!r}")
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
    if not T.get("s47", "").startswith(R["note_start"] + " "): probs.append(f"s47 must start with {R['note_start']!r}")
    if not T.get("s47", "").endswith(" " + R["note_end"]): probs.append(f"s47 must end with {R['note_end']!r}")
    if T.get("s47", "").count(".") < 3: probs.append("s47 needs the middle sentence (active substances)")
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
    if "?" not in T.get("s49", ""): probs.append("s49 needs the question mark in the middle")
    for k in ("s2", "s3", "s30", "s34", "s45"):
        if re.search(r'\b(Germany|German)\b', T.get(k, "")): probs.append(f"{k}: translate Germany")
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
