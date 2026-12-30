import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "overview_title"]
KEYS = list(segs) + EXTRA
HTMLOK = ("h1", "h2", "h3", "h4")

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = s.split("<h3>")[0]  # body only; source dates are checked via REQ
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self): super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t: self.err.append(f"mismatch </{t}> {self.stack[-3:]}")
        else: self.stack.pop()

tpl_full = tpl
for _k in ("h1", "h2", "h3", "h4"): tpl_full = tpl_full.replace(f"[[{_k}]]", segs[_k])
tpl_tags = tags(tpl_full)
NAMES = ["Casgevy", "CRISPR", "CRISPR-Cas9", "BCL11A", "FDA", "EMA", "MHRA", "Vertex", "CRISPR Therapeutics", "CLIMB-151", "CLIMB-141", "exa-cel", "Charité", "Lonvo-z",
         "Pharmacy Times", "Healio", "Innovative Genomics Institute", "Business Wire", "EPAR"]
NAMES_CI = ["busulfa"]
FIXED = ["s61"]
REQ = {"s55": ["FDA", "2026"], "s56": ["MHRA", "2026"], "s57": ["EMA", "Casgevy", "EPAR", "2026"], "s58": ["Pharmacy Times", "FDA", "Casgevy", "2026"],
       "s59": ["Healio", "2026"], "s60": ["CRISPR Therapeutics", "Q2 2026"], "s61": ["Innovative Genomics Institute: CRISPR Clinical Trials – 2026 Update"],
       "s62": ["Vertex", "Business Wire", "2026"],
       "s63": ["EMA", "First gene editing therapy to treat beta thalassemia and severe sickle cell disease", "2023"],
       "s64": ["The Pharmaceutical Journal", "MHRA extends approval for gene-editing therapy to patients aged five years and over", "2026"]}
REFMAP = {"s41": "ev_h", "s42": "low", "s43": "ev_studied", "s45": "ev_type", "s47": "ev_dur", "s49": "ev_fund", "s25": "faq_h", "s52": "note_pattern", "s54": "sources_h"}
Q = ("s16", "s18", "s26", "s28", "s30", "s32", "s34")
DOT = ("s1", "s3", "s6", "s8", "s10", "s11", "s13", "s15", "s22", "s24", "s27", "s29", "s31", "s33", "s35", "s51", "s52", "h1", "h2", "h3", "h4")
COLON = ("s2", "s9", "s36", "s53")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s4", "s5", "s7", "s12", "s14", "s21", "s23", "s25", "s42", "s43", "s45", "s47", "s49", "s54")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", " ;", " .", "patients", "Duration", "conditions", "transfusions", "Conclusion", "hydroxycarbamide"),
         "da": ("transfusions",), "nb": (), "sv": ("transfusions",), "es": ("Update",), "it": ("Update",), "fi": (), "tr": ()}
EN_FRAG = ["In short", "Almost three", "gene scissors", "sickle cell", "beta thalassaemia", "How Casgevy works", "What the studies", "Availability", "The limitations",
           "How the treatment", "What does this mean", "Limitations of", "Conclusion", "Frequently asked", "From what age", "Can children", "Why does", "Is Casgevy a cure",
           "How long does", "Read more", "Charité treats", "gene editing inside", "Encyclopedia:", "How reliable", "Low reliability", "Studied in", "Study type", "Duration",
           "Funding", "Manufacturer", "All 8 evaluable", "General information", "More on this topic", "Sources", "expanded approval", "approval for children", "updated",
           "press release", "recommendation for", "in English", "(English)", "(German)", "German version", "German:", "in German", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ",
           "Medizinisch geprüft", "ärztlich verantwortet", " the ", " and ", " with ", "whether", "treatment", "(UK)", "999", "accessed", "stem cells", "bone marrow",
           "chemotherapy", "conditioning", "transfusions", "children aged", "aged two", "aged five", "age twelve", "the EU", "the USA", "Update:", "Note:",
           "blood-forming", "fetal haemoglobin", "genetic switch", "evaluable", "open-label", "follow-up", "conditional approval", "list price", "Revenue rose",
           "specialised centres", "infection control", "hydroxycarbamide", "sibling donor", "reproductive tissue", "organ damage", "iron overload", "second cancers",
           "Middle East", "Saudi Arabia", "countries", "patients", "Germany", "in Germany", "for children", "with Casgevy"]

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
    base = tpl.replace("[[url_overview]]", R["url_overview"])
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
    en_nums = nums(en.replace("Gene therapy and gene editing – an overview", R["overview_title"]))
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", "ma-faq", "ma-faq-h", "ma-hub-link", "<details>", "<summary>", "<h2>", "<h3>",
                "<strong>", "<b>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", 'data-level="niedrig"', 'target="_blank"']:
        if out.count(cls) != tpl_full.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl_full.count(cls)}")
    for nm in NAMES:
        if out.count(nm) != en.count(nm): probs.append(f"count {nm}: {out.count(nm)} vs {en.count(nm)}")
    for nm in NAMES_CI:
        if out.lower().count(nm) < en.lower().count(nm): probs.append(f"count {nm} (ci): {out.lower().count(nm)} < {en.lower().count(nm)}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|h3|em|b|div|span)[^>]*>', '', chk)
    for k in FIXED: chk = chk.replace(segs[k], "§")
    for k, reqs in REQ.items():
        for r in reqs:
            if r not in T.get(k, ""): probs.append(f"{k} must contain {r!r}")
    for r in sorted({r for rs in REQ.values() for r in rs}, key=len, reverse=True): chk = chk.replace(r, "§")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 100 or "<" in m.TITLE: probs.append("TITLE (<= 100 chars)")
    if not getattr(m, "EXCERPT", "") or len(m.EXCERPT) > 300 or "<" in m.EXCERPT: probs.append("EXCERPT (<= 300 chars, no html)")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if k in HTMLOK:
            if re.sub(r'</?(strong|em)>', '', v).count("<") or re.sub(r'</?(strong|em)>', '', v).count(">"): probs.append(f"only <strong>/<em> allowed in {k}")
        elif "<" in v or ">" in v: probs.append(f"html in {k}")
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
    if "2026" not in T.get("s2", ""): probs.append("s2 needs 2026")
    if T.get("h1", "").count("<em>BCL11A</em>") != 1: probs.append("h1 needs <em>BCL11A</em> once")
    if T.get("h2", "").count("<strong>") != 1 or "39" not in re.findall(r'<strong>(.*?)</strong>', T.get("h2", ""))[0] if T.get("h2", "").count("<strong>") == 1 else True: probs.append("h2: exactly one <strong>…</strong> containing 39")
    if T.get("h3", "").count("<strong>") != 1: probs.append("h3: exactly one <strong>…</strong> (country name)")
    if T.get("h4", "").count("<strong>") != 1 or "2,2" not in T.get("h4", ""): probs.append("h4: exactly one <strong>…</strong> containing 2,2 (decimal comma)")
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
