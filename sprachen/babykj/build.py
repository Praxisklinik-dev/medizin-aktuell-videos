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
    s = s.rsplit("<h3>", 1)[0]  # body only (up to the Sources heading); source dates are checked via REQ
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<[^>]+>', ' | ', s)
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
for _k in HTMLOK: tpl_full = tpl_full.replace(f"[[{_k}]]", segs[_k])
tpl_tags = tags(tpl_full)
NAMES = ["KJ", "CPS1", "FDA", "CRISPR", "Cas9", "Philadelphia", "Hospital of Philadelphia", "MHRA", "NIH", "NSF", "Musunuru", "Ahrens-Nicklas",
         "University of Pennsylvania", "Plausible Mechanism Framework", "Health Affairs", "Paul-Ehrlich-Institut", "Somatic Cell Genome Editing Program",
         "AABB", "HHS", "New England Journal of Medicine", "American Journal of Human Genetics", "N Engl J Med", "Innovative Genomics Institute",
         "Foley &amp; Lardner", "NEJMoa2504747"]
PAIRS = [("DNA", "ADN"), ("RNA", "ARN")]  # es/fr forms counted together
FIXED = ["s66", "s67"]
REQ = {"s63": ["Innovative Genomics Institute", "CRISPR Clinical Trials – 2026 Update"], "s64": ["AABB", "FDA", "2026"], "s65": ["Foley &amp; Lardner", "FDA", "2026"],
       "s66": [segs["s66"]], "s67": [segs["s67"]], "s68": ["Hospital of Philadelphia", "CRISPR", "2026"],
       "s69": ["HHS", "FDA Launches Framework for Accelerating Development of Individualized Therapies for Ultra-Rare Diseases", "2026"],
       "s70": ["Hospital of Philadelphia", "New FDA Plausible Mechanism Framework Spurs Development of Personalized In Vivo Prime Editing Platform", "2026"],
       "s71": ["Health Affairs Forefront", "Refining FDA's Plausible Mechanism Framework, Part 1", "2026"]}
REFMAP = {"s39": "faq_h", "s49": "ev_h", "s50": "low", "s51": "ev_studied", "s53": "ev_type", "s55": "ev_dur", "s57": "ev_fund", "s62": "sources_h"}
Q = ("s23", "s26", "s33", "s40", "s42", "s44", "s46", "s47", "s49")
DOT = ("s1", "s2", "s4", "s5", "s6", "s11", "s12", "s14", "s20", "s21", "s22", "s24", "s27", "s29", "s30", "s31", "s32", "s34", "s36", "s38", "s41", "s43",
       "s48", "s59", "s60", "h1", "h2", "h3", "h4")
COLON = ("s16", "s45", "s61")
COMMA = ("s17", "s18", "s19")
HEAD = ("s3", "s13", "s15", "s25", "s28", "s35", "s37", "s39", "s50", "s51", "s53", "s55", "s57", "s62")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON + COMMA)
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", " ;", " .", "Conclusion", "Note", "base editing", "prime editing", "Conditions", "ammonia", "patients"),
         "da": ("base editing", "prime editing", "ammonia"), "nb": ("base editing", "prime editing", "ammonia", "nitrogen"), "sv": ("ammonia",), "es": (),
         "it": ("Conclusion", "base editing", "prime editing", "in German", "ammonia", "metabolic"), "fi": ("ammonia",), "tr": ()}
EN_FRAG = ["The short answer", "The case of", "approval for a single", "The FDA", "What does this mean", "Opportunities and open", "What comes next",
           "And in Europe", "Limitations of the data", "Conclusion", "Frequently asked", "What is CPS1", "Is baby KJ", "What is the difference",
           "Are tailor-made", "How reliable", "Low reliability", "Studied in", "Study type", "Duration", "Funding", "Note:", "More on this topic", "Sources",
           "in English", "(English)", "(German)", "German version", "in German", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Medizinisch geprüft",
           "ärztlich verantwortet", " the ", " and ", " with ", "whether", " of ", "gene editing", "gene therapy", "gene scissors", "base editing", "prime editing",
           "rare disease", "metabolic", "urea cycle", "approval", "draft guidance", "single case", "comparison group", "follow-up", "side effects", "liver",
           "ammonia", "nitrogen", "children", "treatment", "patients", "one infant", "infusions", "hospital exemption", "Medicinal Products Act", "the EU", "the USA",
           "the UK", "European Medicines Agency", "Department of Health", "National Institutes of Health", "National Science Foundation", "Health and Human Services",
           "research", "open questions"]

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

ok_all = True
meta = {}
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
    if lang == "fr": out = out.replace(R["in_en"] + ":", R["in_en"] + "\u00a0:")
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if re.search(r'<script', out, re.I) or "javascript:" in out.lower(): probs.append("script")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    en_nums = nums(en.replace("Gene therapy and gene editing – an overview", R["overview_title"]))
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", "ma-faq", "ma-faq-h", "ma-hub-link", "<details>", "<summary>", "<h2>", "<h3>",
                "<strong>", "<b>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", 'data-level="niedrig"', 'target="_blank"']:
        if out.count(cls) != tpl_full.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl_full.count(cls)}")
    for nm in NAMES:
        if out.count(nm) != en.count(nm): probs.append(f"count {nm}: {out.count(nm)} vs {en.count(nm)}")
    for a, b in PAIRS:
        if out.count(a) + out.count(b) != en.count(a): probs.append(f"count {a}/{b}: {out.count(a) + out.count(b)} vs {en.count(a)}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = " | ".join(re.sub(r'</?(strong|em)>', '', v) for v in T.values())
    for k, reqs in REQ.items():
        for r in reqs:
            if r not in T.get(k, ""): probs.append(f"{k} must contain {r!r}")
    for r in sorted({r for rs in REQ.values() for r in rs} | set(NAMES) | {R["note_pattern"], R["overview_title"]}, key=len, reverse=True): chk = chk.replace(r, "§")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 110 or "<" in m.TITLE: probs.append("TITLE (<= 110 chars)")
    if not getattr(m, "EXCERPT", "") or len(m.EXCERPT) > 300 or "<" in m.EXCERPT: probs.append("EXCERPT (<= 300 chars, no html)")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if k in HTMLOK:
            vv = re.sub(r'</?(strong|em)>', '', v)
            if "<" in vv or ">" in vv: probs.append(f"only <strong>/<em> allowed in {k}")
        elif "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k, rk in REFMAP.items():
        if T.get(k) != R[rk]: probs.append(f"{k} must be ref {rk!r}: {R[rk]!r}")
    for k in EXTRA:
        if T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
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
    if not T.get("s60", "").endswith(R["note_pattern"]) or not re.match(r'^[^:]{2,20}[\u00a0\u202f]?: ', T.get("s60", "")): probs.append(f"s60 must be '<Note-word>: ' + {R['note_pattern']!r}")
    if "2026" not in T.get("s32", ""): probs.append("s32 needs 2026")
    if T.get("h1", "").count("<strong>") != 1: probs.append("h1: exactly one <strong>…</strong>")
    for k in ("h2", "h3", "h4"):
        if T.get(k, "").count("<em>") != 1 or "<strong>" in T.get(k, ""): probs.append(f"{k}: exactly one <em>…</em>, no <strong>")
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
