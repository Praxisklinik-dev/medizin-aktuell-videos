import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", "AI and lasers: what can it really do?")
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "all_en", "short_play", "short_note", "short_title"]
KEYS = list(segs) + EXTRA
# Serienteile 2 und 4 in derselben Sprache (laut SPRACHEN-PROTOKOLL)
P2 = dict(tr="/tr/lazer-oncesi-yapay-zeka-cilt-tanisi/", es="/es/ia-diagnostico-piel-antes-del-laser/", fr="/fr/ia-diagnostic-peau-avant-laser/", it="/it/ia-diagnosi-pelle-prima-del-laser/", fi="/fi/tekoaly-ihodiagnoosi-ennen-laseria/", da="/da/ai-huddiagnose-foer-laser/", nb="/nb/ki-huddiagnose-for-laser/", sv="/sv/ai-huddiagnos-fore-laser/")
P4 = dict(tr="/tr/lazerde-yapay-zeka-ai-act-mdr-gdpr/", es="/es/ia-laser-reglamento-ia-mdr-rgpd/", fr="/fr/ia-medecine-laser-ai-act-mdr-rgpd/", it="/it/ia-laser-ai-act-mdr-gdpr/", fi="/fi/tekoaly-laser-tekoalyasetus-mdr-gdpr/", da="/da/ai-laser-ai-forordning-mdr-gdpr/", nb="/nb/ki-laser-ai-act-mdr-gdpr/", sv="/sv/ai-lasermedicin-regler-mdr-gdpr/")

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
NAMES = ["Fitzpatrick", "Junge", "Stanford", "Monk", "Matthew Groh", "Groh", "MIT", "Duke University", "npj Digital Medicine", "NiSV", "Nd:YAG", "CO2", "ChatGPT-4o", "Claude Sonnet 4", "Gemini 2.5 Flash", "Grok-3", "Inselspital Bern", "YouTube", "3D"]
FIXED = ["s91", "s92", "s93", "s94", "s95", "s96", "s97", "s99", "s100"]  # Quellentitel unverändert (englisch)
S90_HEAD = "Junge A. et al.: Artificial Intelligence in Cosmetic Dermatology with Regard to Laser Treatments: A Comparative Analysis of AI and Dermatologists’ Decision-Making. Cosmetics 2026;13(1):5 ("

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
    out = tpl.replace("[[url_p2]]", P2[lang]).replace("[[url_p4]]", P4[lang])
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    for ie in (T.get("in_en", ""), T.get("all_en", "")):
        if ie:
            out = out.replace(ie + " ,", ie + ",").replace(ie + " .", ie + ".").replace(ie + " :", ie + ":").replace(ie + " ;", ie + ";")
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
    want = (urls_tpl - {"[[url_p2]]", "[[url_p4]]"}) | {P2[lang], P4[lang]}
    if urls != want: probs.append(f"urls differ {urls - want} {want - urls}")
    for cls in ["ma-faq", "ma-faq-h", "ma-laser-glance", "ma-laser-glance-h", "ma-evidence", "ma-short", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<b>", "<em>", "<iframe", "<figure", "<figcaption", "HSEBEoefD_c"] + NAMES:
        if strip_srcdoc(out).count(cls) != strip_srcdoc(en).count(cls): probs.append(f"count {cls}: {strip_srcdoc(out).count(cls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "(German)", "(English)", "Frequently asked", "At a glance", "In short:", "per cent", "Play Short", "Read more", "this article)", "General information", "Series “", "in German", "AI-generated", "Sources</h3>", "Low reliability", "How reliable", "Studied in", "Study type", "Duration</b>", "Funding</b>", "What this means", "Data gaps", "Black box", "Missing context", "Law:"]:
        if bad in out and not (lang == "fr" and bad in ("Sources</h3>", " ;", " .")): probs.append(f"forbidden/untranslated: {bad!r}")
    if "Görkem Atalay" in out: probs.append("name added")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    if m.LANG != lang: probs.append("LANG")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v or ">" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
        if v != v.strip(): probs.append(f"whitespace around {k}")
    for k in FIXED:
        if T.get(k) != segs[k]: probs.append(f"{k} must stay '{segs[k][:40]}'")
    if not T.get("s90", "").startswith(S90_HEAD): probs.append("s90 must keep the English title up to 'Cosmetics 2026;13(1):5 ('")
    if T.get("s11") == T.get("s77"): pass
    if T.get("s46") != T.get("s78"): probs.append("s46/s78 (Laser safety: who may treat?) must be identical")
    if T.get("s49", "").lower() != T.get("s81", "").lower(): probs.append("s49/s81 (treatment companion) must be identical apart from case")
    if not T.get("s83", "").endswith(" ·"): probs.append("s83 must end with ' ·'")
    for k in ("s2", "s38", "s40", "s42", "s44", "s82"):
        if not T.get(k, "").endswith(":"): probs.append(f"{k} must end with ':'")
    if not T.get("s75", "").endswith(":"): probs.append("s75 must end with ':'")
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
