import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/history-of-the-laser-4-laser-eye-surgery/"
DE_URL = "https://medizin-aktuell.eu/geschichte-des-lasers-4-augenlaser/"

def tags(s):
    return Counter(re.findall(r'<(\w+)', s))

def nums(s):
    s = re.sub(r'<figure class="ma-short".*?</figure>', '', s, flags=re.S)
    s = re.sub(r'<a href="[^"]*"', '', s)
    s = re.sub(r'<h3>.*$', '', s, flags=re.S)  # Quellen separat geprüft
    out = []
    for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s):
        out.append(re.sub(r'[.,\u00a0\u202f ]', '', n))
    return Counter(out)

def src_nums(s):
    m = re.search(r'<h3>.*$', s, flags=re.S)
    s = re.sub(r'<a href="[^"]*"', '', m.group(0))
    return Counter(re.findall(r'\d+', s))

class WF(HTMLParser):
    VOID = {'br', 'img', 'hr', 'meta', 'input', 'link', 'source'}
    def __init__(self):
        super().__init__(); self.stack = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in self.VOID: self.stack.append(t)
    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t:
            self.err.append(f"mismatch </{t}> stack={self.stack[-3:]}")
        else:
            self.stack.pop()

urls_en = set(re.findall(r'href="([^"]+)"', en))
en_nums = nums(en)
en_src_nums = src_nums(en)
en_nosrc = re.sub(r' ?srcdoc="[^"]*"', '', en)

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = importlib.import_module(lang)
    T = dict(m.T)
    out = tpl
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    ie = T.get("in_en", "")
    if ie:
        out = out.replace(ie + " ,", ie + ",").replace(ie + " .", ie + ".").replace(ie + " :", ie + ":").replace(ie + " ;", ie + ";")
    left = re.findall(r'\[\[\w+\]\]', out)
    probs = []
    if left: probs.append(f"placeholders left {left}")
    unused = [k for k in T if f"[[{k}]]" not in tpl]
    if unused: probs.append(f"unused keys {unused}")
    if "\\" in out: probs.append("backslash")
    if re.search(r'<script', out, re.I): probs.append("script")
    if "javascript:" in out.lower(): probs.append("js url")
    if '"' in m.TITLE or '"' in T.get("short_title", ""): probs.append("quote in title")
    out_nosrc = re.sub(r' ?srcdoc="[^"]*"', '', out)
    p = WF(); p.feed(out_nosrc)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out_nosrc)
    exp = tags(en_nosrc).copy(); exp['a'] += 2; exp['p'] += 1
    if tg != exp: probs.append(f"tags differ {tg - exp} / {exp - tg}")
    ln = nums(out)
    if ln != en_nums: probs.append(f"nums differ: extra {ln - en_nums} missing {en_nums - ln}")
    sn = src_nums(out)
    if sn != en_src_nums: probs.append(f"source nums differ: extra {sn - en_src_nums} missing {en_src_nums - sn}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    exp_urls = urls_en | {EN_URL, DE_URL}
    if urls != exp_urls: probs.append(f"urls differ {urls - exp_urls} {exp_urls - urls}")
    for cls in ["ma-faq", "ma-short", "ma-faq-h", "ma-laser-glance", "ma-laser-glance-h", "<details>", "KxfJroG0XNQ", "<h2>", "<h3>", "<li>", "<strong>", "<em>", "IBM", "PRK", "LASIK", "SMILE", "FDA", "PROWL", "Srinivasan", "Trokel", "Wynne", "Blum", "Seiler", "McDonald", "Barraquer", "Peyman", "Pallikaris", "Kurtz", "Juhasz", "Mourou", "Strickland", "Ashkin", "Sekundo", "Nd:YAG", "JAMA"]:
        if out.count(cls) != en.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "Play Short", "The video is only loaded", "Frequently asked", "Did you know", "Read more", "[[", "]]", "  ", " .", " ,", "..", "in English", "(German)", "(English)", "per cent", "this article)"]:
        if bad in out_nosrc: probs.append(f"forbidden/untranslated: {bad!r}")
    if lang != "fr" and "Sources</h3>" in out: probs.append("Sources untranslated")
    if "Görkem Atalay" in out and "Görkem Atalay" not in en: probs.append("name added")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    if m.LANG != lang: probs.append("LANG")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v: probs.append(f"html in {k}")
        if "\n" in v: probs.append(f"newline in {k}")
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
