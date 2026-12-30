import re, sys, hashlib, importlib.util, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("'", "’")
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
ref = json.load(open(f"{HERE}/ref.json", encoding="utf-8"))
EXTRA = ["in_en", "version_en", "version_de", "sirna_title", "sma_title", "aav_title"]
URLKEYS = ["url_sirna", "url_sma", "url_aav"]
KEYS = list(segs) + EXTRA

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f]*\d|\d', s))

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self): super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t: self.err.append(f"mismatch </{t}> {self.stack[-3:]}")
        else: self.stack.pop()

tpl_tags = tags(tpl)
NAMES = ["AAV", "rh74", "PMO", "NSAA", "ESSENCE", "RACER53", "EMA", "FDA", "Roche", "AFM-Téléthon", "Elevidys", "CGTLive", "CHMP",
         "World Duchenne Organization", "TREAT-NMD", "Becker", "Duchenne",
         "Regulatory update on Elevidys gene therapy for Duchenne muscular dystrophy in the EU",
         "Roche slammed with negative EMA CHMP opinion", "Elevidys status timeline", "Mutation specific approaches",
         "Advances in research 2026", "Duchenne and Becker muscular dystrophy"]
# case-insensitive stems (national endings allowed)
NAMES_CI = ["delandistrog", "moxeparvov|moksieparvov|moxéparvov|moxeparvóv", "eteplirs", "golodirs", "viltolars", "casimers|kasimers", "placebo|plasebo|lumelääk"]
NAMES_RX = {"Japan": r'Japan|Jap[oó]n|Giappon', "dystrophin": r'dystrophin|distrofin|dystrofin|dystrofiin', "exon": r'ex[oó]n|ekson|ekzon|eson'}
FIXED = ["s44", "s46", "s48", "s50", "s52", "s54"]
REQ = {"s2": ["4", "2025"],
       "s6": ["delandistrog"], "s9": ["AAV", "rh74"], "s10": ["PMO"],
       "s12": ["8", "9"], "s13": ["51", "53", "45"],
       "s18": ["2023", "4", "Roche", "EMA", "24", "2025"],
       "s19": ["2016", "2019", "2020", "2021", "2018"],
       "s21": ["125", "4", "7", "NSAA", "0,65", "34", "EMA"],
       "s22": ["1", "48", "0,9", "1,7", "5", "24", "ESSENCE"],
       "s24": ["2025"],
       "s27": ["EMA", "2025", "AFM-Téléthon", "2026", "III", "Roche", "FDA", "ESSENCE", "RACER53"],
       "s31": ["EMA", "24", "2025", "Roche"],
       "s35": ["2025"],
       "s43": ["(EMA)", "Elevidys (delandistrogene moxeparvovec)", "24", "2025"],
       "s45": ["Roche", "Regulatory update on Elevidys gene therapy for Duchenne muscular dystrophy in the EU", "25", "2025"],
       "s47": ["CGTLive", "Roche slammed with negative EMA CHMP opinion", "Elevidys status timeline", "8", "2026"],
       "s49": ["World Duchenne Organization", "Mutation specific approaches", "17", "2025"],
       "s51": ["TREAT-NMD", "Mutation specific approaches", "exon skipping", "9", "2026"],
       "s53": ["AFM-Téléthon", "Advances in research 2026", "Duchenne and Becker muscular dystrophy", "2026"]}
REFMAP = {"s1": "inshort", "s29": "faq_h", "s38": "more_h", "s42": "sources_h"}
Q = ("s26", "s30", "s32", "s34", "s36")
DOT = ("s2", "s3", "s27", "s28", "s31", "s33", "s35", "s37", "s41", "s43", "s45", "s47", "s49", "s51", "s53")
COLON = ("s1",)
NODOT = tuple(k for k in segs if k not in Q + DOT + COLON)
HEAD = ("s4", "s5", "s6", "s7", "s8", "s11", "s14", "s17", "s20", "s23", "s29", "s38", "s42")
IN_EN_TPL = tpl.count("[[in_en]]")
ALLOW = {"fr": ("Sources", "Europe", "patients", "Administration", "placebo", "infusion", "muscle", "mutation"),
         "da": ("Status", "Europe", "exon skipping", "exon-skipping", "Exon skipping", "Exon-skipping", "infusion", "mutation"),
         "nb": ("Status", "Europe"), "sv": ("Status", "Europe", "infusion", "mutation"),
         "es": ("Europe",), "it": ("exon skipping", "exon-skipping", "Exon skipping", "Exon-skipping", "infusion"), "fi": (), "tr": ()}
EN_FRAG = ["In short", "Duchenne muscular dystrophy", "muscular dystrophy", "muscle", "gene therapy", "Gene therapy", "exon skipping", "exon-skipping",
           "Exon skipping", "Exon-skipping", "Feature", "How it works", "Who it suits", "Administration", "Approval", "Evidence", "Risks",
           "What does this mean", "Frequently asked", "Related reading", "General information", "Last updated", "Sources", "medical encyclopaedia",
           "patients", "children", "weekly", "infusion", "approved", "refused", "trial", "liver", "kidney", "ambulatory", "mutation",
           " the ", " and ", " with ", " of the ", "[[", "]]", "  ", " .", " ,", " ;", "..", "Medizinisch geprüft", "ärztlich verantwortet",
           "German version", "in German", "(German)", "(English)", "in English", "Germany", "Deutschland", "(UK)", "999", "116 117", "Europe"]

def load(lang):
    sp = importlib.util.spec_from_file_location("lang_" + lang, f"{HERE}/{lang}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def cnt_rx(rx, s): return len(re.findall(rx, s, re.I))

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
    base = tpl
    for uk in URLKEYS: base = base.replace(f"[[{uk}]]", R[uk])
    out = base
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if re.search(r'<script', out, re.I) or "javascript:" in out.lower(): probs.append("script")
    if '"' in m.TITLE or "'" in m.TITLE: probs.append("straight quote in title")
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', m.SLUG) or "duchenne" not in m.SLUG: probs.append("slug: lowercase ascii with hyphens, must contain duchenne")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    ln = nums(out)
    exp_n = Counter(en_nums)
    if ln != exp_n: probs.append(f"nums differ: extra {ln - exp_n} missing {exp_n - ln}")
    urls = re.findall(r'href="([^"]+)"', out)
    exp = re.findall(r'href="([^"]+)"', base)
    if urls != exp: probs.append(f"urls differ: {urls} vs {exp}")
    for cls in ["ma-faq", "ma-faq-h", "wp-block-table",
                "<details>", "<summary>", "<h2>", "<h3>", "<strong>", "<em>", "<section", "<ul>", "<li>", "<a ", "<table>", "<tr>", "<td", "<th>", "<thead>", "<tbody>", "<figure"]:
        if out.count(cls) != tpl.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {tpl.count(cls)}")
    out_nh = re.sub(r'href="[^"]*"', '', out)
    out_cmp = out_nh
    en_cmp = en_nh.replace('European Medicines Agency: Elevidys', 'European Medicines Agency (EMA): Elevidys')  # s43 carries (EMA) in all target languages
    for k in EXTRA: out_cmp = out_cmp.replace(R[k], "")
    for s in ["Gene therapy or splicing modifier? Three routes in spinal muscular atrophy", "siRNA or antisense oligonucleotide?", "AAV or lentiviral vector? Gene therapy delivery compared"]:
        en_cmp = en_cmp.replace(s, "")
    for nm in NAMES:
        if out_cmp.count(nm) != en_cmp.count(nm): probs.append(f"count {nm}: {out_cmp.count(nm)} vs {en_cmp.count(nm)}")
    for nm in NAMES_CI:
        c = cnt_rx(nm, out_cmp); e = cnt_rx(nm, en_cmp)
        if c != e: probs.append(f"count {nm} (ci): {c} vs {e}")
    for nm, rx in NAMES_RX.items():
        c = cnt_rx(rx, out_cmp); e = cnt_rx(rx, en_cmp)
        if c != e: probs.append(f"count {nm} /{rx}/: {c} vs {e}")
    if out.count(R["in_en"]) != IN_EN_TPL: probs.append(f"in_en count {out.count(R['in_en'])} != {IN_EN_TPL}")
    chk = re.sub(r'href="[^"]*"', 'href=""', out)
    chk = re.sub(r'class="[^"]*"', 'class=""', chk)
    chk = re.sub(r'</?(strong|summary|details|section|aside|ul|li|p|h2|h3|em|b|div|span|table|thead|tbody|tr|td|th|figure)[^>]*>', '', chk)
    for k in FIXED: chk = chk.replace(segs[k], "§")
    for k, reqs in REQ.items():
        for r in reqs:
            if not any(alt.lower() in T.get(k, "").replace("\u202f", " ").replace("\u00a0", " ").lower() for alt in r.split("|")): probs.append(f"{k} must contain {r!r}")
    for r in sorted({a for rs in REQ.values() for r in rs for a in r.split("|")}, key=len, reverse=True): chk = chk.replace(r, "§")
    for nm in sorted(NAMES, key=len, reverse=True): chk = chk.replace(nm, "§")
    for bad in EN_FRAG:
        if bad in chk and bad not in ALLOW.get(lang, ()):
            probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if m.LANG != lang: probs.append("LANG")
    if not m.TITLE.strip() or "Duchenne" not in m.TITLE or "?" not in m.TITLE: probs.append("TITLE must contain Duchenne and a question mark")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
        if '"' in v: probs.append(f'straight quote " in {k}')
        if "'" in v: probs.append(f"straight apostrophe ' in {k} (use ’)")
        if lang == "fr" and re.search(r' [;:?!]', v): probs.append(f"fr: normal space before punctuation in {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k, rk in REFMAP.items():
        if T.get(k) != R[rk]: probs.append(f"{k} must be ref {rk!r}: {R[rk]!r}")
    for k in EXTRA:
        if T.get(k) != R[k]: probs.append(f"{k} must be ref: {R[k]!r}")
    if T.get("s41") != R["note_start"] + " " + R["note_end"]: probs.append(f"s41 must be exactly {R['note_start'] + ' ' + R['note_end']!r}")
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
    for k in ("s31", "s33"):
        if not T.get(k, "").startswith(("No", "Nei", "Nej", "Ei", "Hayır", "Non")): probs.append(f"{k} must start with the word for 'No'")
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
