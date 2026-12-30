import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de"]
KEYS = list(segs) + EXTRA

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

tpl_tags = tags(tpl)
NAMES = ["NewLimit", "Coinbase", "Brian Armstrong", "Blake Byers", "Jacob Kimmel", "Kimmel", "Founders Fund", "Thrive Capital", "Kleiner Perkins", "Eli Lilly Ventures",
         "STAT", "Yamanaka", "Shinya Yamanaka", "Life Biosciences", "FDA", "NAION", "MASLD", "MASH", "Rezdiffra"]
MRNA = ["mRNA", "ARNm"]  # es/fr: ARNm
NAMES_CI = ["resmetirom"]  # fi: resmetiromi
DNA = ["DNA", "ADN"]
REQ = {"s57": ["Angel Investors Network: NewLimit", "$435M Series C", "2026"],
       "s58": ["Sacra: NewLimit could productize reprogramming"],
       "s59": ["STAT: Longevity startup NewLimit raises $435 million ahead of first clinical trial", "2026"],
       "s60": ["Longevity.Technology: No limits: NewLimit lands $435m ahead of human trials", "2026"],
       "s61": ["EMA: Rezdiffra (resmetirom)", "EPAR"],
       "s62": ["Fortune: Life Biosciences gets FDA approval for the first partial de-aging human trial", "2026"]}
REFMAP = {"s2": "inshort", "s44": "ev_h", "s45": "low", "s46": "ev_studied", "s48": "ev_type", "s50": "ev_fund", "s35": "faq_h", "s56": "sources_h"}
Q = ("s4", "s10", "s28", "s31", "s33", "s36", "s38", "s40", "s42", "s44")
DOT = ("s1", "s3", "s5", "s6", "s8", "s9", "s15", "s17", "s21", "s22", "s24", "s25", "s30", "s32", "s34", "s37", "s39", "s41", "s43", "s52", "s53")
COLON = ("s2", "s54")
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s7", "s16", "s23", "s26", "s29", "s35", "s45", "s46", "s48", "s50", "s56")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", " ;", " .", "patients", "Note", "Fortune", "placebo", "transcription", "vaccins", "glaucome", "immune", "reprogramming", "animal", "valuation"),
         "da": ("placebo", "vaccine"), "nb": ("placebo",), "sv": ("placebo",), "es": ("placebo", "animal", "fibrosis", "glaucoma"), "it": ("placebo", "animal", "glaucoma", "epigenetic"), "fi": ("placebo",), "tr": ("placebo",)}
EN_FRAG = ["In short", "Longevity research", "Who is behind", "The approach", "Background:", "Stage of development", "Assessment", "The wider field", "What is already",
           "What does this mean", "What happens next", "Frequently asked", "What is partial", "Does the mRNA", "When could", "What helps", "How reliable", "Low reliability",
           "Studied in", "Study type", "Funding", "Note:", "More on this topic", "Sources", "in English", "(English)", "(German)", "German version", "in German",
           "[[", "]]", "  ", " .", " ,", " ;", "..", " & ", "Medizinisch geprüft", "ärztlich verantwortet", " the ", " and ", " with ", "whether", " of ", " is ",
           "liver cells", "fatty liver", "transcription factors", "lipid nanoparticles", "partial reprogramming", "gene therapy", "cell nucleus", "clinical trial",
           "according to the company", "start-up", "financing round", "valuation", "billion dollars", "million dollars", "Nobel Prize", "stem cell", "immune cells",
           "blood vessel", "animal", "tumours", "safety and tolerability", "peer-reviewed", "conditional marketing", "fibrosis", "placebo", "percent", "family doctor",
           "liver clinic", "investment advice", "Last updated", "research really shows", "the EU", "the USA", "glaucoma", "optic nerve", "vaccine", "genome",
           "epigenetic", "reprogramming", "rejuvenat", "ageing", "aging", "trial"]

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
    out = tpl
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
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', tpl)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-evidence", "ma-evidence-h", "ma-evidence-badge", "ma-evidence-note", "ma-faq", "ma-faq-h", "ma-hub-link", "<details>", "<summary>", "<h2>", "<h3>",
                "<strong>", "<b>", "<em>", "<aside", "<section", "<ul>", "<li>", "<a ", 'data-level="niedrig"', 'target="_blank"']:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    for nm in NAMES:
        if out.count(nm) != en.count(nm): probs.append(f"count {nm}: {out.count(nm)} vs {en.count(nm)}")
    for nm in NAMES_CI:
        if out.lower().count(nm) < en.lower().count(nm): probs.append(f"count {nm} (ci): {out.lower().count(nm)} < {en.lower().count(nm)}")
    if sum(out.count(d) for d in MRNA) != en.count("mRNA"): probs.append(f"count mRNA/ARNm: {sum(out.count(d) for d in MRNA)} vs {en.count('mRNA')}")
    if sum(out.count(d) for d in DNA) != en.count("DNA"): probs.append(f"count DNA/ADN: {sum(out.count(d) for d in DNA)} vs {en.count('DNA')}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|h3|em|b|div|span)[^>]*>', '', chk)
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
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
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
    if not re.fullmatch(r'MASLD\)', T.get("s20", "")): probs.append("s20 must be exactly 'MASLD)'")
    if re.match(r'[,;.]', T.get("s13", "")): probs.append("s13 must not start with punctuation (template adds the comma)")
    if "2026" not in T.get("s53", "") or "2027" not in T.get("s52", ""): probs.append("s53 needs 2026 / s52 needs 2027")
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
