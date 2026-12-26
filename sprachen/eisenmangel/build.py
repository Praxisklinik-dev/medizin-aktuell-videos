import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["crumb", "in_en", "version_en", "version_de"]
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
en_nums = nums(en)
NAMES = ["CRP", "Onkopedia", "DGHO", "NHS", "Stoffel NU", "Lancet Haematology", "112"]
FIXED = ["s63"]
REFMAP = {"s3": "kasten_h", "s43": "warn_h", "s49": "faq_h", "s56": "read_more", "s60": "sources_h"}
Q = ("s50", "s52", "s54")
DOT = ("s2", "s5", "s7", "s9", "s11", "s13", "s15", "s17", "s19", "s22", "s24", "s26", "s28", "s32", "s36", "s40", "s42", "s48", "s51", "s53", "s55", "s64")
# s15 ends with "," in EN ("As it progresses,") – allowed to end with "," or nothing; s17 ends "cause of" (no dot)
DOT = tuple(k for k in DOT if k not in ("s15", "s17"))
COLON = ("s1", "s6", "s8", "s10", "s12", "s21", "s23", "s25", "s27", "s56")
NODOT = ("s3", "s4", "s14", "s16", "s18", "s20", "s29", "s30", "s31", "s33", "s34", "s35", "s37", "s38", "s39", "s41", "s43", "s44", "s45", "s46", "s47",
         "s49", "s57", "s58", "s59", "s60", "s61", "s62")
EN_URLS = re.findall(r'href="([^"]+)"', en)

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
    out = tpl.replace("[[title]]", m.TITLE).replace("[[url_ferritin]]", R["url_ferritin"]).replace("[[url_spinach]]", R["url_spinach"])
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if "<script" in out or "javascript:" in out.lower() or "<style" in out: probs.append("script/style")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    en_n = Counter(en_nums)
    if lang == "nb": en_n["113"] += 1
    if ln != en_n: probs.append(f"nums differ: extra {ln - en_n} missing {en_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = list(EN_URLS)
    exp[exp.index("/en/medical-encyclopedia/f/ferritin/")] = R["url_ferritin"]
    exp[exp.index("/en/myth-check-spinach-iron/")] = R["url_spinach"]
    # read-more block: ferritin -> same lang; german version -> EN + DE
    i = exp.index("/en/medical-encyclopedia/f/ferritin/"); exp[i] = R["url_ferritin"]
    i = exp.index("/medizin-lexikon/e/eisenmangel/"); exp[i:i+1] = ["https://medizin-aktuell.eu/en/medical-encyclopedia/i/iron-deficiency/", "https://medizin-aktuell.eu/medizin-lexikon/e/eisenmangel/"]
    exp.remove("/en/medical-encyclopedia/i/"); 
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-lex-crumb", "ma-kasten", "ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-lex-src", "ma-lex-note",
                "<details>", "<summary>", "<h2", "<li>", "<strong>", "<aside", "<section", "<ul", "<em>"] + NAMES:
        if out.count(cls) != en.count(cls) and not (lang == "nb" and cls == "112"): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    if out.count("[[in_en]]") or out.count(R["in_en"]) != 7: probs.append(f"in_en count {out.count(R['in_en'])} != 7 (6 hints + crumb)")
    chk = re.sub(r'href="[^"]*"', 'href=""', out).replace("NHS: Iron deficiency anaemia", "")
    if not T.get("s61", "").startswith("NHS: Iron deficiency anaemia"): probs.append("s61 must start with 'NHS: Iron deficiency anaemia' (source title stays English)")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "(German)",
                "Frequently asked", "At a glance", "Read more", "Sources</h2>", "Medical Quiz", "Medical Encyclopedia", "German version", "English version",
                "Last updated", "accessed", "iron stores", "Iron deficiency", "iron deficiency", "Anaemia", "Haemoglobin", "Restless legs", "restless legs",
                "When to see a doctor", "Call 112", "Dr. med.", " & ", "EU emergency number", "In brief", "Symptoms</h2>", "Causes</h2>", "Diagnosis</h2>",
                "Treatment</h2>", "Iron-rich foods", "German Society", "tiredness", "Tiredness", "myth check"]:
        if bad in chk and not (lang == "fr" and bad in ("Sources</h2>", "Causes</h2>", " ;", " .")):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.SLUG != R["slug"]: probs.append(f"slug must be {R['slug']}")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE or len(m.TITLE) > 40 or "<" in m.TITLE: probs.append("TITLE must be the short term name")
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
    if not T.get("s32", "").startswith(","): probs.append("s32 must start with ','")
    if T.get("s17", "").endswith("."): probs.append("s17 must not end with '.' (sentence continues with the link)")
    for k in ("s61", "s62", "s64"):
        if "2026" not in T.get(k, ""): probs.append(f"{k} needs 2026")
    if "NHS" not in T.get("s61", ""): probs.append("s61 needs NHS")
    if "Onkopedia" not in T.get("s62", "") or "DGHO" not in T.get("s62", ""): probs.append("s62 needs Onkopedia + DGHO")
    if "112" not in T.get("s48", ""): probs.append("s48 needs 112")
    if "CRP" not in T.get("s32", ""): probs.append("s32 needs CRP")
    if "pica" not in T.get("s19", "").lower(): probs.append("s19 needs (pica)")
    if m.TITLE.lower() not in T.get("s2", "").lower()[:80] and lang not in ("fi",): pass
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
