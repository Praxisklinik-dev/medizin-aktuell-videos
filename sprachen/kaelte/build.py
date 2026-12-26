import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en"]
KEYS = list(segs) + EXTRA
SLUGS = {"tr": "soguk-hava-hasta-eder-mi", "es": "el-frio-provoca-resfriados", "fr": "le-froid-rend-il-malade",
         "it": "il-freddo-fa-ammalare", "fi": "sairastuttaako-kylma", "da": "bliver-man-syg-af-kulde",
         "nb": "blir-man-syk-av-kulde", "sv": "blir-man-sjuk-av-kyla"}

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
en_nums = nums(en)
NAMES = ["IQWiG", "CDC", "Centers for Disease Control and Prevention", "Cardiff", "Yale", "Boston", "Johnson", "Eccles", "Foxman", "Huang",
         "Gesundheitsinformation.de", "Erkältung", "About Common Cold", "Preventing Respiratory Illnesses",
         "Acute cooling of the feet and the onset of common cold symptoms", "Family Practice",
         "Temperature-dependent innate defense against the common cold virus limits viral replication at warm temperature in mouse airway cells",
         "PNAS", "Cold virus replicates better at cooler temperatures", "Cold exposure impairs extracellular vesicle swarm–mediated nasal antiviral immunity",
         "J Allergy Clin Immunol", "AAAAI", "ScienceDaily", "COVID-19", "°C"]
FIXED = ["s58", "s61", "s63", "s64", "s66", "s67", "s69"]
REFMAP = {"s2": "verdict_label", "s3": "verdict", "s5": "kasten_h", "s11": "h_myth", "s14": "h_research", "s26": "h_means", "s32": "faq_h",
          "s41": "ev_h", "s42": "ev_badge", "s43": "ev_studied", "s45": "ev_type", "s47": "ev_duration", "s49": "ev_funding",
          "s52": "disclaimer", "s53": "sources_h"}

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
    out = tpl.replace("[[url_antibiotics]]", ref[lang]["url_antibiotics"])
    en_cmp = en.replace("[[url_antibiotics]]", ref[lang]["url_antibiotics"])
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if "<script" in out or "javascript:" in out.lower(): probs.append("script")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    if urls != re.findall(r'href="([^"]+)"', en_cmp): probs.append(f"urls differ")
    for cls in ["ma-verdict", "ma-verdict-label", 'data-v="teilweise"', "ma-kasten", "ma-faq", "ma-faq-h", "ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note",
                'data-level="mittel"', "<details>", "<summary>", "<h2", "<h3", "<li>", "<strong>", "<b>", "<em>", "<aside", "<section", "<ul"] + NAMES:
        if out.count(cls) != en_cmp.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en_cmp.count(cls)}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)",
                "Frequently asked", "At a glance", "general information", "Sources</h3>", " percent", "per cent", "Verdict", "Where the myth", "What the research",
                "What this means", "How reliable", "Studied in", "Study type", "Funding", "as of ", "Myth check", "myth check", "Moderate reliability", "Partly true",
                "Dr. med.", " & ", "not reported", "accessed", "reviewed", "AAAAI summary", "In short", "common cold<", "rhinoviruses<", "Humans ("]:
        if bad in chk and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .", "Verdict")) and not (lang == "it" and bad == "per cent" and "per cent " not in chk and not chk.endswith("per cent")):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != SLUGS[lang]: probs.append(f"slug must be {SLUGS[lang]}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE.startswith(ref[lang]["title_pattern"].split(":")[0] + ":") and not (lang == "fr" and m.TITLE.startswith("Vrai ou faux")): probs.append("TITLE must start with series name like title_pattern")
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
        if T.get(k) != ref[lang][rk]: probs.append(f"{k} must be ref {rk!r}: {ref[lang][rk]!r}")
    for k in EXTRA:
        if T.get(k) != ref[lang][k]: probs.append(f"{k} must be ref: {ref[lang][k]!r}")
    if T.get("s54") != "Gesundheitsinformation.de (IQWiG):": probs.append("s54 fixed")
    if T.get("s57") != "CDC:" or T.get("s60") != "CDC:": probs.append("s57/s60 must be 'CDC:'")
    if T.get("s62") != "Johnson C, Eccles R:" or T.get("s65") != "Foxman EF et al.:" or T.get("s68") != "Yale University:": probs.append("s62/s65/s68 fixed")
    if not re.match(r'.+ \(„?Erkältung“?\)$', T.get("s55", "")) and "Erkältung" not in T.get("s55", ""): probs.append("s55 must keep Erkältung")
    if "2026" not in T.get("s56", "") or "2026" not in T.get("s59", ""): probs.append("s56/s59 need 2026")
    if not T.get("s70", "").startswith("Huang D et al.: Cold exposure impairs extracellular vesicle swarm–mediated nasal antiviral immunity. J Allergy Clin Immunol 2022 –"): probs.append("s70 must keep citation")
    if "AAAAI" not in T.get("s71", ""): probs.append("s71 needs AAAAI")
    if T.get("s73") != "ScienceDaily": probs.append("s73 fixed")
    if "(IQWiG)" not in T.get("s12", ""): probs.append("s12 needs (IQWiG)")
    if "(CDC)" not in T.get("s16", ""): probs.append("s16 needs (CDC)")
    if "IQWiG" not in T.get("s27", ""): probs.append("s27 needs IQWiG")
    for k in ("s19", "s33", "s35", "s37", "s39", "s41"):
        if not T.get(k, "").endswith("?"): probs.append(f"{k} must end with ?")
    for k in ("s1", "s4", "s6", "s7", "s8", "s9", "s10", "s12", "s13", "s15", "s18", "s20", "s21", "s22", "s23", "s24", "s25", "s29", "s34", "s36", "s38", "s40", "s51", "s52"):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
    for k in ("s16", "s27", "s30"):
        if re.search(r'[.]$', T.get(k, "")): probs.append(f"{k} must not end with '.'")
    for k in ("s17", "s28", "s31", "s44", "s46", "s48", "s50", "s71", "s72"):
        if re.search(r'[.]$', T.get(k, "")): probs.append(f"{k} must not end with '.'")
    if not T.get("s29", "").startswith("–"): probs.append("s29 must start with –")
    if not T.get("s72", "").strip() or len(T.get("s72", "")) > 6: probs.append("s72 is the word 'and'")
    if T.get("s56", "").endswith(".") or not T.get("s56", "").endswith(")"): probs.append("s56 must end with )")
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
