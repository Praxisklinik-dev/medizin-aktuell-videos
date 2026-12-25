import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read()
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "all_en"]
KEYS = list(segs) + EXTRA
LM1 = {"tr": "lazer-epilasyon-kalici-mi", "es": "depilacion-laser-es-permanente", "fr": "epilation-laser-definitive", "it": "epilazione-laser-e-permanente", "fi": "laserkarvanpoisto-pysyva", "da": "laser-haarfjerning-permanent", "nb": "laser-harfjerning-permanent-myte", "sv": "laser-harborttagning-permanent-myt"}

def tags(s): return Counter(re.findall(r'<(\w+)', s))
def nums(s):
    s = re.sub(r'<a href="[^"]*"', '', s)
    return Counter(re.sub(r'[.,\u00a0\u202f ]', '', n) for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s))
DATE_SEGS = ["s136", "s138", "s142", "s148"]  # Quellen-Daten landesüblich -> ausgeklammert
def nums_wo_dates(s, T=None):
    for k in DATE_SEGS:
        s = s.replace((T or segs)[k], "")
    return nums(s)

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr'}
    def __init__(self): super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t: self.err.append(f"mismatch </{t}> {self.stack[-3:]}")
        else: self.stack.pop()

tpl_tags = tags(tpl)
en_nums = nums_wo_dates(en)
urls_tpl = set(re.findall(r'href="([^"]+)"', tpl))
NAMES = ["BfS", "NiSV", "IARC", "AUVA", "AWMF", "BfR", "IPL", "CO2", "UV", "JAMA Dermatol", "Journal of Dermatology", "Medical Journal of Australia", "Journal of Clinical and Aesthetic Dermatology", "Environmental Health", "Environ Health", "Chuang", "erbium:YAG", "013-095", "032-022OL", "S3", "S2k", "Hering", "Vasold", "Hauri", "Hohl", "Bolt", "Hengstler", "Eshleman", "Huang", "Bala", "Nixon", "MDedge", "ecancer:", "PMID", "Lancet Oncology", "dichlorobenzidine", "Dichlorobenzidine", "Medizin Aktuell", "Deutsches Ärzteblatt", "gesetze-im-internet.de", "Strahlung und Strahlenschutz", "Grundlagen der Lasersicherheit", "M 080", "PMC", "PubMed", "Photochem Photobiol", "Curr Probl Dermatol", "Arch Toxicol", "J Invest Dermatol", "J Clin Aesthet Dermatol"]
FIXED = ["s135", "s139", "s140", "s141", "s144", "s145", "s146", "s147"]
HEADS = {"s134": "MDedge: Consider plumes from laser hair removal a biohazard – ", "s138": "ecancer: UV tanning beds and UV radiation moved up to highest cancer risk category by IARC (", "s137": "AUVA: ", "s149": "Deutsches Ärzteblatt: ", "s143": "NiSV "}
MUST_CONTAIN = {"s136": "Strahlung und Strahlenschutz (", "s137": "Grundlagen der Lasersicherheit (", "s142": "013-095", "s143": "gesetze-im-internet.de", "s148": "032-022OL", "s134": "Chuang GS et al., JAMA Dermatol 152(12), 1320–1326 (2016)", "s138": "Lancet Oncology", "s92": "116 117"}

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = importlib.import_module(lang)
    T = dict(m.T)
    probs = []
    missing = [k for k in KEYS if k not in T]
    extra = [k for k in T if k not in KEYS]
    if missing: probs.append(f"missing keys {missing}")
    if extra: probs.append(f"extra keys {extra}")
    out = tpl.replace("@@LM1@@", f"https://medizin-aktuell.eu/{lang}/{LM1[lang]}/")
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    for ie in (T.get("in_en", ""), T.get("all_en", "")):
        if ie:
            out = out.replace(ie + " ,", ie + ",").replace(ie + " .", ie + ".").replace(ie + " :", ie + ":").replace(ie + " ;", ie + ";")
    left = re.findall(r'\[\[\w+\]\]', out)
    if left: probs.append(f"placeholders left {left}")
    if "\\" in out: probs.append("backslash")
    if "<script" in out or "javascript:" in out.lower(): probs.append("script")
    if '"' in m.TITLE: probs.append("quote in title")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    if tg != tpl_tags: probs.append(f"tags differ {tg - tpl_tags} / {tpl_tags - tg}")
    if out.count("<!-- wp:") != en.count("<!-- wp:"): probs.append("block comments differ")
    ln = nums_wo_dates(out, T)
    en_n = Counter(en_nums)
    if lang == "nb": en_n["113"] += 1
    if ln != en_n: probs.append(f"nums differ: extra {ln - en_n} missing {en_n - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    urls_exp = {u.replace("@@LM1@@", f"https://medizin-aktuell.eu/{lang}/{LM1[lang]}/") for u in urls_tpl}
    if urls != urls_exp: probs.append(f"urls differ {urls - urls_exp} {urls_exp - urls}")
    for cls in ["ma-laser-glance", "ma-laser-glance-h", "ma-faq", "ma-faq-h", "ma-warn", "ma-warn-h", "ma-warn-112", "ma-evidence", "ma-evidence-badge", "ma-evidence-note", "ma-evidence-h", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<table>", "<tr>", "<th>", "<td>", 'data-level="niedrig"', "wp-block-table", "&amp;", "112"] + NAMES:
        if out.count(cls) != en.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    body = re.sub(r'href="[^"]*"', 'href=""', out)
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "in German", "(English)", "Frequently asked", "At a glance", "General information", "Sources</h3>", "Low reliability", "How reliable", "Studied in", "Study type", "Duration</b>", "per cent", " percent ", "Read more:", "More laser series", "Last updated", "What many people", "What this means for you", "Continue to Part", "Back to Part", "this article)", "Laser myths checked", "When to see a doctor", "Claim and reality", "Limits of the evidence", "in German)"]:
        if bad in body and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .")): probs.append(f"forbidden/untranslated: {bad!r}")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    if m.LANG != lang: probs.append("LANG")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(" \t"): probs.append(f"whitespace around {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    for k, h in HEADS.items():
        if not T.get(k, "").startswith(h): probs.append(f"{k} must start with '{h}'")
    for k, h in MUST_CONTAIN.items():
        if h not in T.get(k, ""): probs.append(f"{k} must contain '{h}'")
    for k in ("s120", "s124", "s127"):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    if not T.get("s122", "").endswith("·") or not T.get("s122", "").startswith("·"): probs.append("s122 must start and end with '·'")
    for k in ("s113", "s115", "s117"):
        if T.get(k, "").endswith(":"): probs.append(f"{k} label without ':'")
    for k in ("s37", "s39", "s41"):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} label must end with ':'")
    for k in ("s52", "s54", "s56", "s58", "s68", "s71", "s94"):
        if T.get(k, "").rstrip().endswith("."): probs.append(f"{k} must not end with '.' (link follows)")
    for k in ("s53", "s55", "s57", "s59", "s69", "s72", "s95", "s121", "s123", "s125", "s126", "s128", "s129", "s130", "s131"):
        if T.get(k, "").rstrip().endswith("."): probs.append(f"{k} link text must not end with '.'")
    for k in ("s60", "s73", "s132"):
        if not T.get(k, "").endswith("."): probs.append(f"{k} must end with '.'")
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
