import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "overview_title", "crispr_title"]
KEYS = list(segs) + EXTRA
HTMLOK = ("h1", "h2", "h3", "h4", "h5")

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
NAMES = ["CRISPR", "Cas9", "BEAM-301", "BEAM-101", "PM577a", "EPI-321", "risto-cel", "Casgevy", "ESGCT", "Wilson", "FSHD", "DUX4", "G6PC1", "ATP7B",
         "R83C", "H1069Q", "CPS1", "Philadelphia", "ASH", "American Society of Hematology", "European Society of Gene and Cell Therapy", "EMA",
         "clinicaltrials.gov", "CTIS", "Beam Therapeutics", "Prime Medicine", "CRISPR Medicine News", "EurekAlert", "Musunuru", "HBG1", "HBG2", "BEACON",
         "N Engl J Med", "New England Journal of Medicine", "NEJMoa2504747", "NEJMoa2504835", "Gierke", "autotem", "LDL", "KJ"]
STEMS = [("busulfa", 2), ("Ham(burg|bourg|puri)|Amburgo", 1)]  # case-insensitive stems (fi busulfaani etc.)
PAIRS = [("DNA", "ADN")]  # es/fr forms counted together
FIXED = ["s84", "s85"]
REQ = {"s78": ["Beam Therapeutics", "BEAM-301", "ESGCT 2026", "2026"], "s79": ["Beam Therapeutics", "BEAM-301", "1/2", "2026"], "s80": ["Prime Medicine", "PM577a", "2026"],
       "s81": ["CRISPR Medicine News", "EPI-321", "2026"], "s82": ["European Society of Gene and Cell Therapy", "(ESGCT)"],
       "s83": ["(EMA)", "Casgevy", "autotem", "2024"], "s84": [segs["s84"]], "s85": [segs["s85"]], "s86": ["EurekAlert", "ASH", "2026"]}
REFMAP = {"s63": "faq_h", "s52": "ev_h", "s53": "low", "s54": "ev_studied", "s56": "ev_type", "s58": "ev_dur", "s60": "ev_fund", "s77": "sources_h"}
Q = ("s34", "s45", "s52", "s64", "s66", "s68", "s70", "s72")
DOT = ("s1", "s3", "s6", "s8", "s10", "s12", "s14", "s15", "s16", "s17", "s19", "s20", "s22", "s24", "s26", "s27", "s28", "s31", "s36", "s38", "s40", "s42", "s44",
       "s62", "s65", "s67", "s69", "s71", "s73", "s74", "h1", "h2", "h3", "h4", "h5")
COLON = ("s2", "s5", "s7", "s9", "s13", "s32", "s35", "s37", "s39", "s41", "s46", "s48", "s75", "s76")
HEAD = ("s4", "s11", "s18", "s21", "s23", "s25", "s29", "s43", "s53", "s54", "s56", "s58", "s60", "s63", "s77")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", "base editing", "prime editing", "Note", "Duration", "patients"), "da": ("base editing", "prime editing"), "nb": ("base editing", "prime editing"),
         "sv": (), "es": (), "it": ("base editing", "prime editing", "editing epigenetico"), "fi": (), "tr": ()}
# English fragments that must not survive (matched on word boundaries, case-sensitive)
EN_FRAG = ["In short", "Three tools", "Base editing: hope", "Prime editing: first", "Epigenetic editing: FSHD", "Putting it in context", "What gene editing",
           "Furthest along", "What does this mean", "Limitations and open", "What happens next", "Read more", "How reliable", "Low reliability", "Studied in",
           "Study type", "Duration", "Funding", "Frequently asked", "More on this topic", "Also of interest", "Sources", "Note:", "in English", "(English)", "(German)",
           "German version", "in German", "Medizinisch geprüft", "ärztlich verantwortet",
           "the", "and", "with", "of", "liver", "patients", "treatment", "trial", "trials", "copper", "muscle", "sugar", "scissors", "children", "germline",
           "gene editing", "base editing", "prime editing", "epigenetic editing", "Wilson disease", "sickle cell", "glycogen storage", "muscular dystrophy",
           "approval", "approved", "control group", "company", "results", "cells", "blood", "disease", "stem cells", "chemotherapy", "fasting", "starch",
           "serious", "adverse", "infusion reactions", "encyclopedia", "specialist centre", "open-label", "manufacturer", "manufacturers", "very small groups",
           "six months", "six treated", "first patient", "respective"]
RAW_FRAG = ["[[", "]]", "  ", " .", " ,", " ;", "..", " & "]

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
    base = tpl.replace("[[url_overview]]", R["url_overview"]).replace("[[url_babykj]]", R["url_babykj"]).replace("[[url_crispr]]", R["url_crispr"])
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
    en_cmp = en.replace("Gene therapy and gene editing – an overview", R["overview_title"]).replace("CRISPR-Cas9 or base editing? The difference compared", R["crispr_title"])
    en_nums = nums(en_cmp)
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", "ma-faq", "ma-faq-h", "ma-hub-link", "<details>", "<summary>", "<h2>", "<h3>",
                "<strong>", "<b>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", 'data-level="niedrig"', 'target="_blank"']:
        if out.count(cls) != tpl_full.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl_full.count(cls)}")
    out_nohref = re.sub(r'href="[^"]*"', '', out); en_nohref = re.sub(r'href="[^"]*"', '', en_cmp)
    for nm in NAMES:
        if out_nohref.count(nm) != en_nohref.count(nm): probs.append(f"count {nm}: {out_nohref.count(nm)} vs {en_nohref.count(nm)}")
    for st, n in STEMS:
        c = len(re.findall(st, out_nohref, re.I))
        if c != n: probs.append(f"count stem {st}: {c} vs {n}")
    for a, b in PAIRS:
        if out_nohref.count(a) + out_nohref.count(b) != en_nohref.count(a): probs.append(f"count {a}/{b}: {out_nohref.count(a) + out_nohref.count(b)} vs {en_nohref.count(a)}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = " | ".join(re.sub(r'</?em>', '', v) for v in T.values())
    for k, reqs in REQ.items():
        for r in reqs:
            if r not in T.get(k, ""): probs.append(f"{k} must contain {r!r}")
    for r in sorted({r for rs in REQ.values() for r in rs} | set(NAMES) | {R["note_pattern"], R["overview_title"], R["crispr_title"]}, key=len, reverse=True): chk = chk.replace(r, "§")
    for bad in EN_FRAG:
        if bad in ALLOW.get(lang, ()): continue
        if re.search(r'(?<![A-Za-zÀ-ÿ])' + re.escape(bad) + r'(?![A-Za-zÀ-ÿ])', chk): probs.append(f"forbidden/untranslated: {bad!r}")
    for bad in RAW_FRAG:
        if bad in chk: probs.append(f"forbidden: {bad!r}")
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
            vv = re.sub(r'</?em>', '', v)
            if "<" in vv or ">" in vv: probs.append(f"only <em> allowed in {k}")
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
    np_ = R["note_pattern"]; np_first = np_.split(". ")[0] + "."; np_last = np_.rsplit(". ", 1)[1]
    s74 = T.get("s74", "")
    if not re.match(r'^[^:]{2,20}[\u00a0\u202f]?: ', s74) or np_first not in s74 or not s74.endswith(np_last) or s74.count(". ") < 2:
        probs.append(f"s74 must be '<Note-word>: ' + {np_first!r} + <sentence: none of the therapies approved> + {np_last!r}")
    if "2026" not in T.get("s3", "") or "2026" not in T.get("s13", ""): probs.append("s3/s13 need 2026")
    for k, nm, n in (("h1", "G6PC1", 1), ("h2", "ATP7B", 1), ("h3", "DUX4", 2), ("h4", "New England Journal of Medicine", 1), ("h5", "New England Journal of Medicine", 1)):
        if T.get(k, "").count(f"<em>{nm}</em>") != n or T.get(k, "").count("<em>") != n: probs.append(f"{k}: exactly {n}× <em>{nm}</em>")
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
