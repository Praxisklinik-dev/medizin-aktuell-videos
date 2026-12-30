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
NAMES = ["CRISPR-Cas9", "Cas9", "pegRNA", "David Liu", "Broad Institute", "BEAM-302", "BEAM-101", "PM359", "PM577a", "CPS1", "Casgevy", "Philadelphia", "Wilson",
         "Beam Therapeutics", "Prime Medicine", "New England Journal of Medicine", "clinicaltrials.gov", "NCT07748403", "Komor", "Anzalone", "NIBIB", "Musunuru", "Gori",
         "BioPharm International", "µM", "112", "N Engl J Med", "Nature", "p47phox", "DNA"]
NAMES_CI = ["risto-cel"]
FIXED = ["s125", "s127", "s126", "s128", "s130", "s132", "s134", "s136", "s138", "s140", "s142"]
REQ = {"s129": ["NIBIB (National Institutes of Health)", "Scientists unveil search-and-replace genome editing", "2019"],
       "s131": ["Prime Medicine", "PM359", "2025"],
       "s133": ["Musunuru K et al.", "Patient-specific in vivo gene editing to treat a rare genetic disease. N Engl J Med 2025; 392: 2235–43", "NIH", "2025"],
       "s135": ["Gori JL et al.", "Prime editing for p47phox-deficient chronic granulomatous disease. N Engl J Med 2025", "2025"],
       "s137": ["Beam Therapeutics", "BEAM-302", "2026"],
       "s139": ["BioPharm International", "Beam’s risto-cel meets primary endpoint in sickle cell trial", "2026"],
       "s141": ["Prime Medicine", "PM577a", "2026"]}
REFMAP = {"s1": "inshort", "s63": "ev_h", "s74": "ev_h", "s64": "low", "s75": "low", "s65": "ev_studied", "s76": "ev_studied", "s67": "ev_type", "s78": "ev_type",
          "s69": "ev_dur", "s80": "ev_dur", "s71": "ev_fund", "s82": "ev_fund", "s101": "warn_h", "s106": "faq_h", "s123": "note_pattern", "s124": "sources_h"}
Q = ("s14", "s28", "s39", "s96", "s100", "s107", "s109", "s111", "s113", "s115", "s117", "s120")
DOT = ("s2", "s3", "s31", "s33", "s35", "s37", "s38", "s73", "s84", "s87", "s89", "s91", "s93", "s95", "s105", "s108", "s110", "s112", "s114", "s116", "s118", "s123",
       "s125", "s127", "s129", "s131", "s133", "s135", "s137", "s139", "s141")
COLON = ("s1", "s29", "s34", "s36", "s40", "s86", "s88", "s90", "s92", "s94")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s4", "s85", "s101", "s106", "s119", "s124", "s5", "s6", "s7", "s41", "s42", "s43", "s44")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", " ;", " .", "patients", "Principe", "Duration", "infections"),
         "da": ("Princip", "Metode"), "nb": ("Princip", "Metode"), "sv": ("Princip", "Metod"),
         "es": ("Principio",), "it": ("Principio", "Metodo"), "fi": (), "tr": ("Prensip",)}
EN_FRAG = ["In short", "Feature", "Principle", "Tool", "What can be changed", "Double-strand", "Typical limits", "Clinical status", "Approval", "How can I tell", "News reports",
           "rewritten", "switched off", "Inside or outside", "For patients", "Where do base", "In little more", "When</th>", "Method", "What happened", "Significance",
           "February", "December", "October", "inside the body", "outside the body", "An infant", "people treated", "patients", "first results", "How reliable", "Low reliability",
           "Studied in", "Study type", "Duration", "Funding", "Manufacturer", "So far", "Published in", "Limits and open", "No long-term", "Getting into", "Demanding",
           "Unintended", "Very rare", "What does this mean", "For most", "When to see", "If you", "After gene", "Call 112", "Frequently asked", "Is prime editing better",
           "Are there", "Are the changes", "Can I already", "Which diseases", "How does this differ", "More on this topic", "General information", "Last updated",
           "in English", "(English)", "(German)", "German version", "German:", "in German", "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Medizinisch geprüft", "ärztlich verantwortet",
           "gene scissors", "sickle cell", "the liver", " the ", " and ", " with ", "whether", "treatment", "(UK)", "999", "manufacturer press release", "news release", "accessed",
           "find and replace", "Find and replace", "Pencil and eraser", "single-letter", "guide RNA", "reverse transcriptase", "lipid nanoparticles", "bone marrow", "white blood cells",
           "liver enzymes", "control group", "follow-up", "conference data", "life expectancy", "daughter cells", "egg or sperm", "specialist centres", "patient organisations",
           "point of contact", "self-pay", "genetic counselling", "breathlessness", "reduced consciousness", "copper storage", "metabolic disorder", "early infancy", "a single case",
           "licence application", "primary endpoint", "pain crises", "stem cells", "chronic granulomatous disease", "alpha-1 antitrypsin", "Wilson disease", "beta thalassaemia",
           "medical encyclopedia", "Beyond the gene scissors", "or stem cell transplant", "In vivo or ex vivo", "chemotherapy", "infections", "infertility", "mutation can", "ruled out"]

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def strip_src(s):  # source list excluded from fragment check for fixed titles
    return s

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
    exp_n = Counter(en_nums)
    if lang == "nb": exp_n["113"] += 1
    if ln != exp_n: probs.append(f"nums differ: extra {ln - exp_n} missing {exp_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-faq", "ma-faq-h", "wp-block-table",
                "<details>", "<summary>", "<h2>", "<h3>", "<strong>", "<b>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", "<table>", "<tr>", "<td", "<th>", 'colspan="2"', 'data-level="niedrig"']:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    for nm in NAMES:
        c = out.count(nm) + (out.count("ADN") if nm == "DNA" else 0)
        if c != en.count(nm): probs.append(f"count {nm}: {c} vs {en.count(nm)}")
    for nm in NAMES_CI:
        if out.lower().count(nm) != en.lower().count(nm): probs.append(f"count {nm} (ci): {out.lower().count(nm)} vs {en.lower().count(nm)}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|h3|em|b|div|span|table|thead|tbody|tr|td|th|figure)[^>]*>', '', chk)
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
    for k in ("in_en", "version_en", "version_de", "overview_title"):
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
    if not T.get("s31", "").startswith(","): probs.append("s31 must start with ',' (continues the bold lead s30)")
    if T.get("s105", "").count("112") != 1: probs.append("s105 needs 112 once")
    if lang == "nb" and "113" not in T.get("s105", ""): probs.append("nb: s105 needs 113")
    if T.get("s18") != T.get("s19"): probs.append("s18/s19 must be identical (no)")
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
