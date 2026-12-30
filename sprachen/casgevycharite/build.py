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
HTMLOK = ("h1", "h2")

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
NAMES = ["Casgevy", "CRISPR", "Cas9", "BCL11A", "Charité", "Vertex", "GKV-Spitzenverband", "G-BA", "EMA", "FDA", "MHRA", "NEJM", "New England Journal of Medicine",
         "CLIMB-131", "CLIMB THAL-111", "CLIMB SCD-121", "COVID-19", "exa-cel", "Lonvo-z", "CRISPR Therapeutics", "Healio", "Locatelli", "Frangoul", "Tübingen", "EBMT",
         "apotheke adhoc", "Pharmazeutische Zeitung", "Deutsches Ärzteblatt", "Sickle Cell Disease News", "Blood Adv", "N Engl J Med"]
NAMES_CI = ["busulfa"]
INN = ["exagamglog", "eksagamglog"]  # international or localised INN stem
BERLIN = ["Berlin", "Berlín", "Berlino", "Berliin"]
FIXED = ["s155", "s156"]
REQ = {"s146": ["apotheke adhoc", "Casgevy", "CRISPR", "2026"], "s147": ["Pharmazeutische Zeitung"], "s148": ["Deutsches Ärzteblatt", "2026"],
       "s149": ["Sickle Cell Disease News", "2026"], "s150": ["EMA", "Casgevy", "EPAR", "2026"], "s151": ["FDA", "2026"], "s152": ["MHRA", "2026"],
       "s153": ["Healio", "exa-cel", "NEJM", "2024"], "s154": ["EMA", "First gene editing therapy to treat beta thalassemia and severe sickle cell disease", "2023"],
       "s155": [segs["s155"]], "s156": [segs["s156"]], "s157": ["Tübingen", "EBMT 2026", "exa-cel", "2025"], "s158": ["exa-cel", "Blood Adv 2025;9:6502–6510"]}
REFMAP = {"s2": "inshort", "s99": "faq_h", "s121": "ev_h", "s122": "moderate", "s123": "ev_studied", "s125": "ev_type", "s127": "ev_dur", "s129": "ev_fund",
          "s133": "moderate", "s134": "ev_studied", "s136": "ev_type", "s138": "ev_dur", "s140": "ev_fund", "s145": "sources_h"}
Q = ("s15", "s56", "s64", "s81", "s83", "s100", "s101", "s103", "s105", "s107", "s109", "s111", "s120", "s121", "s132")
DOT = ("s1", "s3", "s6", "s8", "s10", "s12", "s14", "s16", "s20", "s22", "s24", "s25", "s27", "s28", "s30", "s48", "s51", "s53", "s55", "s82", "s85", "s87", "s89",
       "s91", "s93", "s95", "s96", "s98", "s102", "s104", "s106", "s108", "s110", "s112", "s131", "s142", "s143", "s159", "h1", "h2")
COLON = ("s2", "s5", "s7", "s9", "s11", "s13", "s18", "s19", "s21", "s23", "s50", "s52", "s54", "s84", "s86", "s88", "s90", "s92", "s113", "s144")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s4", "s17", "s26", "s29", "s31", "s32", "s33", "s36", "s39", "s42", "s45", "s49", "s57", "s58", "s59", "s60", "s68", "s72", "s76", "s97", "s99",
        "s122", "s123", "s125", "s127", "s129", "s133", "s134", "s136", "s138", "s140", "s145")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", " ;", " .", "patients", "Duration", "transfusion", "Conclusion", "possible", "Note", "placebo", "Principe", "Conditions"),
         "da": ("transfusion", "donor", "placebo"), "nb": ("transfusion", "donor", "placebo"), "sv": ("transfusion", "placebo"), "es": ("placebo", "transfusion", "fetal"),
         "it": ("Conclusion", "placebo", "in German", "fetal"), "fi": ("placebo",), "tr": ("placebo", "fetal")}
EN_FRAG = ["In short", "At a glance", "Active substance", "EU approval", "Other countries", "Procedure:", "Limitations", "What is beta", "How the treatment",
           "Collecting stem", "Gene scissors", "Making space", "Return:", "Reimbursement", "What the studies", "Beta thalassaemia", "Sickle cell", "Patients treated",
           "Main goal", "Result NEJM", "Long-term data", "Deaths, cancer", "The limitations", "Burden:", "Effort:", "donor transplant", "Standard treatment",
           "Stem cell transplant", "Principle", "Donor needed", "Chemotherapy", "Rejection", "Experience", "decades", "What does this mean", "specialist centre",
           "Do not interrupt", "family planning", "Children under", "Take follow-up", "Conditional approval", "Conclusion", "Frequently asked", "What is Casgevy",
           "Who is Casgevy", "Can Casgevy", "How much does", "Is the change", "Does the effect", "What are the side", "Read more", "now approved for children",
           "gene editing inside", "reach the clinic", "Encyclopedia:", "In vivo or ex vivo", "How reliable", "Moderate reliability", "Studied in", "Study type",
           "Duration", "Funding", "Manufacturer", "Humans", "humans", "Note:", "More on this topic", "Sources", "As of:", "in English", "(English)", "(German)",
           "German version", "in German", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Medizinisch geprüft", "ärztlich verantwortet", " the ", " and ", " with ",
           "whether", " of ", "patients", "treatment", "transfusion", "stem cell", "bone marrow", "chemotherapy", "haemoglobin", "gene therapy", "gene scissors",
           "fetal", "confidential", "the EU", "the USA", "the UK", "999", "evaluable", "open-label", "follow-up", "list price", "pain crisis", "quality of life",
           "fertility", "veno-occlusive", "graft-versus-host", "iron chelation", "sibling", "donor", "not applicable", "possible", "expected", "years", "months",
           "approved", "approval", "single patient", "comparison group", "control group", "congress data", "registry", "platelets", "placebo", "orphan",
           "Medical Research Act", "statutory", "insurers", "first time", "matched", "clinical trial"]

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
    base = tpl.replace("[[url_overview]]", R["url_overview"]).replace("[[url_kinder]]", R["url_kinder"])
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
    en_nums = nums(en.replace("Gene therapy and gene editing – an overview", R["overview_title"]))
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-kasten", "ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", "ma-faq", "ma-faq-h", "ma-hub-link", "<details>", "<summary>", "<h2>", "<h3>",
                "<strong>", "<b>", "<em>", "<aside", "<section", "<ul>", "<ol>", "<li>", "<table>", "<thead>", "<tbody>", "<tr>", "<th>", "<td>", "<a ", 'data-level="mittel"', 'target="_blank"']:
        if out.count(cls) != tpl_full.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl_full.count(cls)}")
    for nm in NAMES:
        if out.count(nm) != en.count(nm): probs.append(f"count {nm}: {out.count(nm)} vs {en.count(nm)}")
    for nm in NAMES_CI:
        if out.lower().count(nm) < en.lower().count(nm): probs.append(f"count {nm} (ci): {out.lower().count(nm)} < {en.lower().count(nm)}")
    if sum(out.lower().count(b) for b in INN) < en.lower().count("exagamglog"): probs.append(f"count INN stem: {sum(out.lower().count(b) for b in INN)} < {en.lower().count('exagamglog')}")
    if sum(out.count(b) for b in BERLIN) < en.count("Berlin"): probs.append(f"count Berlin*: {sum(out.count(b) for b in BERLIN)} < {en.count('Berlin')}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = re.sub(r'<[^>]+>', '', out)
    for k, reqs in REQ.items():
        for r in reqs:
            if r not in T.get(k, ""): probs.append(f"{k} must contain {r!r}")
    for r in sorted({r for rs in REQ.values() for r in rs} | set(NAMES), key=len, reverse=True): chk = chk.replace(r, "§")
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
    for k in NODOT:
        if re.search(r'[.:,]$', T.get(k, "")): probs.append(f"{k} must not end with '.' ':' or ','")
    for k in HEAD:
        if re.search(r'[.:,;?!]$', T.get(k, "")): probs.append(f"{k} heading must not end with punctuation")
    note_first = R["note_pattern"].split(". ")[0] + "."
    if note_first not in T.get("s143", ""): probs.append(f"s143 must contain {note_first!r}")
    if "2026" not in T.get("s159", "") or "2026" not in T.get("s8", ""): probs.append("s159/s8 need 2026")
    if re.match(r'[,;.]', T.get("s82", "")): probs.append("s82 must not start with punctuation")
    h1 = T.get("h1", "")
    if not re.match(r'<strong>[^<]+:</strong> ', h1) or h1.count("<strong>") != 1 or h1.count("<em>BCL11A</em>") != 1: probs.append("h1: must start with <strong>…:</strong> and contain <em>BCL11A</em> once")
    if T.get("h2", "").count("<em>BCL11A</em>") != 1 or "<strong>" in T.get("h2", ""): probs.append("h2: exactly one <em>BCL11A</em>, no <strong>")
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
