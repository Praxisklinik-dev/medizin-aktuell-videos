import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
EN_TITLE = "Myth check: Do antibiotics help against a cold?"
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", EN_TITLE)
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "short_play", "short_note", "short_title"]
KEYS = list(segs) + EXTRA
SLUGS = {"tr": "antibiyotik-soguk-alginligina-iyi-gelir-mi", "es": "antibioticos-resfriado-mito", "fr": "antibiotiques-rhume-mythe",
         "it": "antibiotici-raffreddore-mito", "fi": "antibiootit-flunssa-myytti", "da": "antibiotika-forkoelelse-myte",
         "nb": "antibiotika-forkjolelse-myten", "sv": "antibiotika-forkylning-myt"}
WHO = {"tr": "DSÖ", "es": "OMS", "fr": "OMS", "it": "OMS", "fi": "WHO", "da": "WHO", "nb": "WHO", "sv": "WHO"}

def strip_srcdoc(s): return re.sub(r'srcdoc="[^"]*"', '', s)
def tags(s): return Counter(re.findall(r'<(\w+)', strip_srcdoc(s)))
def nums(s):
    s = strip_srcdoc(s)
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<iframe[^>]*>', '', s)
    s = re.sub(r'<figure[^>]*>', '', s)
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
en_nums = nums(en)
urls_tpl = set(re.findall(r'href="([^"]+)"', tpl))
NAMES = ["Cochrane", "Kenealy", "Arroll", "gesund.bund.de", "Techniker Krankenkasse", "CDC", "Centers for Disease Control and Prevention",
         "YouTube", "Görkem Atalay", "CD000247", "Healthy Habits", "Antibiotic Do’s and Don’ts", "Antibiotics for the common cold",
         "Cochrane Database of Systematic Reviews", "Antimicrobial resistance", "Erkältung", "Antibiotika nehmen oder nicht", "ZPfencLG988"]
FIXED = ["s48"]
REFMAP = {"s2": "verdict_label", "s3": "verdict", "s4": "h_myth", "s7": "h_research", "s13": "h_means", "s21": "faq_h", "s30": "ev_h",
          "s31": "ev_badge", "s32": "ev_studied", "s34": "ev_type", "s36": "ev_duration", "s38": "ev_funding", "s41": "disclaimer",
          "s42": "short_caption", "s43": "sources_h"}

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
    out = tpl
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if out.count("<script") != en.count("<script"): probs.append("script")
    if "javascript:" in out.lower(): probs.append("js url")
    if '"' in m.TITLE or '"' in T.get("short_title", "") or '"' in T.get("short_play", "") or '"' in T.get("short_note", ""): probs.append("quote in title/short")
    p = WF(); p.feed(strip_srcdoc(out))
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    if urls != urls_tpl: probs.append(f"urls differ {urls - urls_tpl} {urls_tpl - urls}")
    so, se = strip_srcdoc(out), strip_srcdoc(en)
    for cls in ["ma-verdict", "ma-verdict-label", 'data-v="falsch"', "ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note",
                'data-level="hoch"', "ma-short", "<details>", "<summary>", "<h2", "<h3", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption",
                "youtube-nocookie", "<aside", "<section", "<ul", "<!-- wp:"] + NAMES:
        if so.count(cls) != se.count(cls): probs.append(f"count {cls}: {so.count(cls)} vs {se.count(cls)}")
    who_n = so.count("WHO") + (so.count(WHO[lang]) if WHO[lang] != "WHO" else 0)
    if who_n != se.count("WHO"): probs.append(f"WHO/{WHO[lang]} count {who_n} vs {se.count('WHO')}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)",
                "Frequently asked", "Play short", "general information", "Sources</h3>", " percent", "per cent", "Verdict", "Where the myth", "What the research",
                "What this means", "How reliable", "Studied in", "Study type", "Funding", "as of ", "Myth check", "myth check", "High reliability", "placebo-controlled",
                "Dr. med.", " & ", "runny nose", "Humans:", "not stated", "summary)", "fact sheet", "Federal Ministry"]:
        if bad in chk and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .", "Verdict")) and not (lang == "it" and bad == "per cent" and "per cent " not in chk and not chk.endswith("per cent")):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != SLUGS[lang]: probs.append(f"slug must be {SLUGS[lang]}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE.startswith(ref[lang]["title_pattern"].split(":")[0] + ":") and not (lang == "fr" and m.TITLE.startswith("Vrai ou faux")): probs.append("TITLE must start with series name like title_pattern")
    if T.get("short_title") != m.TITLE: probs.append("short_title must equal TITLE")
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
    for k in ("versions_pre", "versions_en", "versions_mid", "versions_de", "short_play", "short_note"):
        if T.get(k) != ref[lang][k]: probs.append(f"{k} must be ref: {ref[lang][k]!r}")
    if not T.get("s44", "").startswith("Kenealy T, Arroll B. Antibiotics for the common cold. Cochrane Database of Systematic Reviews 2025, CD000247 (") or not T.get("s44", "").endswith(")"):
        probs.append("s44 must keep the original citation, only '(summary)' translated")
    if not re.match(r'gesund\.bund\.de \(.+\): Erkältung \(.+\)$', T.get("s45", "")): probs.append("s45 pattern: gesund.bund.de (<Erklärung>): Erkältung (<auf Deutsch>)")
    if not re.match(r'Techniker Krankenkasse: Erkältung – Antibiotika nehmen oder nicht\? \(.+\)$', T.get("s46", "")): probs.append("s46 pattern")
    if not re.search(r'\((WHO|' + WHO[lang] + r')\): Antimicrobial resistance – ', T.get("s47", "")): probs.append("s47 pattern: <Name> (WHO): Antimicrobial resistance – <fact sheet>")
    if "(placebo)" not in T.get("s9", "") and "placebo" not in T.get("s9", "").lower(): probs.append("s9 needs placebo")
    if "(CDC)" not in T.get("s6", ""): probs.append("s6 needs (CDC)")
    if "(" + WHO[lang] + ")" not in T.get("s11", "") and "(WHO)" not in T.get("s11", ""): probs.append("s11 needs (WHO) abbreviation")
    for k in ("s22", "s24", "s26", "s28", "s30"):
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in ("s5", "s6", "s8", "s9", "s10", "s11", "s12", "s14", "s20", "s23", "s25", "s27", "s29", "s40", "s41", "s42"):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    if not re.search(r"[.?]$", T.get("s1", "")): probs.append("s1 must end with . or ?")
    if not T.get("s15", "").endswith(":"): probs.append("s15 must end with ':'")
    for k in ("s16", "s17", "s18", "s19", "s33", "s35", "s37", "s39"):
        if re.search(r'[.]$', T.get(k, "")): probs.append(f"{k} must not end with '.'")
    if T.get("s42", "").count("Görkem Atalay") != 1: probs.append("s42 needs Görkem Atalay once")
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
