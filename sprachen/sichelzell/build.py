import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "crispr_title", "invivo_title"]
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
NAMES = ["National Institute for Health and Care Excellence", "CRISPR-Cas9", "NICE", "EMA", "NHS England", "TA1044", "112", "exa-cel"]
NAMES_CI = []
REGEX_CI = {"autotem": r'autotem'}
FIXED = ["s57", "s59", "s61", "s63"]
DATE_SEGS = ["s56", "s58", "s60", "s62"]  # source lines: dates in local format, checked by required substrings
REQ = {"s56": ["EMA", "First gene editing therapy to treat beta thalassemia and severe sickle cell disease", "2023"],
       "s58": ["NICE", "Exagamglogene autotemcel for treating severe sickle cell disease in people 12 years and over", "TA1044"],
       "s60": ["NHS England", "Revolutionary gene-editing therapy for sickle cell", "2025"],
       "s62": ["Was ist eine Stammzelltransplantation?", "2026"]}
REFMAP = {"s1": "inshort", "s32": "warn_h", "s37": "faq_h", "s52": "note_pattern", "s55": "sources_h"}
Q = ("s29", "s38", "s40", "s42", "s44", "s50")
DOT = ("s2", "s3", "s30", "s31", "s36", "s39", "s41", "s43", "s45", "s52")
COLON = ("s1", "s53")
COMMA = ()
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + COMMA)
HEAD = ("s4", "s32", "s37", "s46", "s55", "s5", "s7", "s8", "s11", "s14", "s17", "s20", "s23", "s26")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources",), "da": ("donor",), "nb": ("donor",), "sv": ("donator",), "es": (), "it": (), "fi": (), "tr": ()}
EN_FRAG = ["In short", "Feature", "How it works", "Source of cells", "Preparation", "Evidence", "Risks", "Availability", "What does this mean",
           "When to get", "Fever with", "A pain crisis", "Chest pain", "Call 112", "Frequently asked", "Can gene therapy", "Do you need", "Why is",
           "Is this the same", "Related reading", "in the medical encyclopedia", "General information", "Last updated", "Also of interest", "Sources",
           " the ", " and ", " with ", "stem cell", "sickle cell", "donor", "chemotherapy", "haemoglobin", "blood cancer", "pivotal trial", "matched",
           "(UK)", "999", "116 117", "[[", "]]", "  ", " .", " ,", " ;", "..", "Medizinisch geprüft", "ärztlich verantwortet", "German version", "in German",
           "(German)", "(English)", "in English", "Deutschland", "Germany", "Austrian Health Portal", "what is a stem cell transplant", "approval for younger"]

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
    base = tpl.replace("[[url_crispr]]", R["url_crispr"]).replace("[[url_invivo]]", R["url_invivo"]).replace("[[url_casgevy]]", R["url_casgevy"])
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
    out_n = out
    for k in DATE_SEGS:
        if T.get(k): out_n = out_n.replace(T[k], segs[k])
    ln = nums(out_n)
    exp_n = Counter(en_nums)
    if lang == "nb": exp_n["113"] += 1
    if ln != exp_n: probs.append(f"nums differ: extra {ln - exp_n} missing {exp_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-warn", "ma-warn-h", "ma-warn-112", "ma-faq", "ma-faq-h", "ma-hub-link", "wp-block-table",
                "<details>", "<summary>", "<h2>", "<h3>", "<strong>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", "<table>", "<tr>", "<td", "<th>", "<thead>", "<tbody>", "<figure"]:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    out_nh = re.sub(r'href="[^"]*"', '', out)
    for nm in NAMES:
        if out_nh.count(nm) != en_nh.count(nm): probs.append(f"count {nm}: {out_nh.count(nm)} vs {en_nh.count(nm)}")
    for nm in NAMES_CI:
        if out_nh.lower().count(nm) != en_nh.lower().count(nm): probs.append(f"count {nm} (ci): {out_nh.lower().count(nm)} vs {en_nh.lower().count(nm)}")
    for nm, rx in REGEX_CI.items():
        c = len(re.findall(rx, out_nh, re.I)); e = len(re.findall(rx, en_nh, re.I))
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
    for k in COMMA:
        if not T.get(k, "").endswith(","): probs.append(f"{k} must end with ','")
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    if T.get("s36", "").count("112") != 1: probs.append("s36 needs 112 once")
    if lang == "nb" and "113" not in T.get("s36", ""): probs.append("nb: s36 needs 113")
    if T.get("s49", "") != T.get("s49", "").lower(): probs.append("s49 must be lowercase conjunction")
    if T.get("s48", "")[:1] != T.get("s48", "")[:1].lower(): probs.append("s48 must start lowercase")
    for k in ("s9","s10","s12","s13","s15","s16","s18","s19","s21","s22","s24","s25","s27","s28"):
        v = T.get(k, "")
        if v and v[:1] != v[:1].lower() and not v[:1].isdigit() and not re.match(r"(EU|AB|CRISPR|UK)", v): probs.append(f"{k} table cell must start lowercase")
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
