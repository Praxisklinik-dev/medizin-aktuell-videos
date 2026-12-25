import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/ai-laser-medicine-ai-act-mdr-gdpr/"
DE_URL = "https://medizin-aktuell.eu/ki-laser-ki-verordnung-mdr-datenschutz/"
EURLEX_EN = "https://eur-lex.europa.eu/eli/reg/2024/1689/oj?locale=en"
EURLEX_LOCALE = {"tr": "en", "es": "es", "fr": "fr", "it": "it", "fi": "fi", "da": "da", "nb": "en", "sv": "sv"}

def tags(s):
    return Counter(re.findall(r'<(\w+)', s))

def nums(s):
    s = re.sub(r'<figure class="ma-short".*?</figure>', '', s, flags=re.S)
    s = re.sub(r'<a href="[^"]*"', '', s)
    out = []
    for n in re.findall(r'\d[\d.,\u00a0\u202f ]*\d|\d', s):
        out.append(re.sub(r'[.,\u00a0\u202f ]', '', n))
    return Counter(out)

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
en_nosrc = re.sub(r' ?srcdoc="[^"]*"', '', en)

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = importlib.import_module(lang)
    T = dict(m.T)
    eurlex = EURLEX_EN.replace("locale=en", "locale=" + EURLEX_LOCALE[lang])
    T["url_eurlex"] = eurlex
    out = tpl
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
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
    urls = set(re.findall(r'href="([^"]+)"', out))
    exp_urls = (urls_en - {EURLEX_EN}) | {eurlex, EN_URL, DE_URL}
    if urls != exp_urls: probs.append(f"urls differ {urls - exp_urls} {exp_urls - urls}")
    for cls in ["ma-laser-glance", "ma-faq", "ma-short", "ma-faq-h", "<details>", "dgiZXMRXwHk", "<h2>", "<h3>", "<li>", "<strong>", "<em>", "BfArM", "MDCG 2019-11", "MDCG 2025-6", "COM(2025) 1023", "2024/1689", "2026/1744", "2017/745", "2024/2853", "KI-MIG", "NiSV", "MDR", "CE"]:
        if out.count(cls) != en.count(cls): probs.append(f"count {cls}: {out.count(cls)} vs {en.count(cls)}")
    for bad in ["Medizinisch geprüft", "ärztlich verantwortet", "Play short", "The video is only loaded", "At a glance", "Frequently asked", "Read more:", "[[", "]]", "  ", " .", " ,", "..", "in English", "(German)", "(English)"]:
        if bad in out_nosrc: probs.append(f"forbidden/untranslated: {bad!r}")
    if lang != "fr" and "Sources</h3>" in out: probs.append("Sources untranslated")
    if "Görkem Atalay" not in out: probs.append("name missing")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    if m.LANG != lang: probs.append("LANG")
    for k, v in T.items():
        if not v.strip(): probs.append(f"empty {k}")
        if "<" in v and k not in ("url_eurlex",): probs.append(f"html in {k}")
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
