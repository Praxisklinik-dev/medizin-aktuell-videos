import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en_src.html", encoding="utf-8").read().replace("[[short_title]]", "Why lasers hit only the target – selective photothermolysis").replace("[[url_p2]]", "/en/history-of-the-laser-2-first-medical-lasers/").replace("[[url_p4]]", "/en/history-of-the-laser-4-laser-eye-surgery/")
segs = json.load(open(f"{HERE}/segments.json", encoding="utf-8"))
EXTRA = ["versions_pre", "versions_en", "versions_mid", "versions_de", "in_en", "all_en", "short_play", "short_note", "short_title"]
KEYS = list(segs) + EXTRA
URLS = {  # Serienteile 2 und 4 in derselben Sprache (laut Protokoll)
 "tr": ("/tr/lazerin-tarihi-2-tipta-ilk-lazerler/", "/tr/lazerin-tarihi-4-goz-lazeri/"),
 "es": ("/es/historia-del-laser-2-primeros-laseres-medicina/", "/es/historia-del-laser-4-cirugia-laser-ocular/"),
 "fr": ("/fr/histoire-du-laser-2-premiers-lasers-medecine/", "/fr/histoire-du-laser-4-chirurgie-laser-yeux/"),
 "it": ("/it/storia-del-laser-2-primi-laser-medicina/", "/it/storia-del-laser-4-chirurgia-laser-occhi/"),
 "fi": ("/fi/laserin-historia-2-ensimmaiset-laserit/", "/fi/laserin-historia-4-silmalaser/"),
 "da": ("/da/laserens-historie-2-foerste-lasere-medicin/", "/da/laserens-historie-4-oejenlaser/"),
 "nb": ("/nb/laserens-historie-2-forste-lasere-medisin/", "/nb/laserens-historie-4-oyelaser/"),
 "sv": ("/sv/laserns-historia-2-forsta-lasrarna-medicin/", "/sv/laserns-historia-4-ogonlaser/"),
}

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
urls_en = set(re.findall(r'href="([^"]+)"', en))
NAMES = ["R. Rox Anderson", "John A. Parrish", "Anderson", "Parrish", "Science", "Massachusetts General Hospital", "Boston", "Oon Tian Tan", "New England Journal of Medicine", "Nd:YAG", "CO2", "Melanie Grossman", "Journal of the American Academy of Dermatology", "Cynosure", "FDA", "Reiter", "Lasers in Medical Science", "NiSV", "PicoSure", "YouTube", "SMILE", "Grossman", "Taylor", "Graudenz", "Raulin", "MDedge", "Dermatology Times", "Archives of Dermatology", "Der Hautarzt"]
FIXED = ["s90", "s92", "s93", "s94", "s95", "s97"]  # Quellentitel unverändert (englisch)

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
    out = tpl.replace("[[url_p2]]", URLS[lang][0]).replace("[[url_p4]]", URLS[lang][1])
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
    # Quellendatum s96 landesüblich -> für Zahlenvergleich EN-Fassung einsetzen
    out_n = out.replace(T.get("s96", "@@"), segs["s96"]) if T.get("s96") else out
    ln = nums(out_n)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    if "s96" in T and not ("31" in T["s96"] and "2012" in T["s96"] and T["s96"].startswith("Dermatology Times: FDA clears PicoSure for tattoo removal")): probs.append("s96 title/date")
    if "s91" in T and not T["s91"].startswith("Graudenz K, Raulin C: Von Einsteins Quantentheorie zur modernen Lasertherapie. Der Hautarzt 54, 575–582 (2003, "): probs.append("s91 must keep title")
    urls = set(re.findall(r'href="([^"]+)"', out))
    exp_urls = (urls_en - {"/en/history-of-the-laser-2-first-medical-lasers/", "/en/history-of-the-laser-4-laser-eye-surgery/"}) | set(URLS[lang]) | {"https://medizin-aktuell.eu/en/history-of-the-laser-3-selective-photothermolysis/", "https://medizin-aktuell.eu/geschichte-des-lasers-3-selektive-photothermolyse/"}
    if urls != exp_urls: probs.append(f"urls differ {urls - exp_urls} {exp_urls - urls}")
    for cls in ["ma-faq", "ma-faq-h", "ma-laser-glance", "ma-laser-glance-h", "ma-short", "<details>", "<summary>", "<h2>", "<h3>", "<li>", "<strong>", "<em>", "<iframe", "<figure", "<figcaption", "VlAWTK_F2NM"] + NAMES:
        if strip_srcdoc(out).count(cls) != strip_srcdoc(en).count(cls): probs.append(f"count {cls}: {strip_srcdoc(out).count(cls)} vs {strip_srcdoc(en).count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "[[", "]]", "  ", " .", " ,", " ;", "..", "in English", "(German)", "(English)", "Frequently asked", "At a glance", "Did you know", "percent", "Play Short", "Read more", "this article)", "General information", "Series \"", "in German", "AI-generated", "Sources</h3>", "Vascular laser</a>", "How lasers work</a>", "Treatment companion</a>", "In short:"]:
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
    if not (T.get("s28") == T.get("s38") == T.get("s43")): probs.append("s28/s38/s43 (Did you know?) must be identical")
    if T.get("s34") != T.get("s85"): probs.append("s34/s85 (Vascular laser) must be identical")
    if not T.get("s80", "").startswith("· ") or not T.get("s80", "").endswith(" ·"): probs.append("s80 must start with '· ' and end with ' ·'")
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
