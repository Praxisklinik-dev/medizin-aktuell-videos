import re, sys, hashlib, importlib, json
from collections import Counter
from html.parser import HTMLParser

HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
en = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "/en/fractures-of-the-thumb-base-bennett-rolando-and-winterstein-fractures-diagnosis-and-treatment/"
DE_URL = "/frakturversorgung-am-daumengrundglied/"
WILHELM_EN = "/en/wilhelm-denervation-pain-treatment-for-the-wrist-and-tennis-elbow/"

def tags(s):
    return Counter(re.findall(r'<(\w+)', s))

def nums(s):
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
en_tags = tags(en)

ok_all = True
meta = {}
for lang in sys.argv[1:] or ["tr", "es", "fr", "it", "fi", "da", "nb", "sv"]:
    m = importlib.import_module(lang)
    T = dict(m.T)
    T["wilhelm_url"] = m.WILHELM_URL
    out = tpl
    for k, v in T.items():
        out = out.replace(f"[[{k}]]", v)
    out = out.replace("<li> <strong>", "<li><strong>")
    left = re.findall(r'\[\[\w+\]\]', out)
    probs = []
    if left: probs.append(f"placeholders left {left}")
    unused = [k for k in T if f"[[{k}]]" not in tpl]
    if unused: probs.append(f"unused keys {unused}")
    if "\\" in out: probs.append("backslash")
    if re.search(r'<script', out, re.I): probs.append("script")
    if "javascript:" in out.lower(): probs.append("js url")
    p = WF(); p.feed(out)
    if p.err or p.stack: probs.append(f"wellformed {p.err} {p.stack}")
    tg = tags(out)
    exp = en_tags.copy(); exp['a'] += 2; exp['li'] += 2
    if tg != exp: probs.append(f"tags differ {tg - exp} / {exp - tg}")
    ln = nums(out)
    exp_nums = en_nums.copy()
    if lang == "nb": exp_nums["113"] += 1
    if ln != exp_nums: probs.append(f"nums differ: extra {ln - exp_nums} missing {exp_nums - ln}")
    urls = set(re.findall(r'href="([^"]+)"', out))
    exp_urls = (urls_en - {WILHELM_EN}) | {m.WILHELM_URL, EN_URL, DE_URL}
    if urls != exp_urls: probs.append(f"urls differ {urls - exp_urls} {exp_urls - urls}")
    for cls in ["ma-kasten", "ma-faq", "ma-evidence", "ma-warn", "ma-warn-112", "ma-weiterlesen", "ma-evidence-badge", "ma-evidence-note", "ma-faq-h", "ma-note", 'data-level="niedrig"']:
        if out.count(cls) != en.count(cls): probs.append(f"class {cls}")
    if "Medizinisch geprüft" in out or "ärztlich verantwortet" in out: probs.append("forbidden phrase")
    if len(m.SEO_TITLE) > 60: probs.append(f"seo title {len(m.SEO_TITLE)}")
    if len(m.SEO_DESC) > 155: probs.append(f"seo desc {len(m.SEO_DESC)}")
    if not m.SEO_TITLE.endswith(" | Medizin Aktuell"): probs.append("seo suffix")
    if not re.fullmatch(r'[a-z0-9-]+', m.SLUG): probs.append("slug chars")
    path = f"{HERE}/{lang}.html"
    open(path, "w", encoding="utf-8").write(out)
    sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
    meta[lang] = dict(title=m.TITLE, seo_title=m.SEO_TITLE, seo_desc=m.SEO_DESC, focus=m.FOCUS, slug=m.SLUG, excerpt=m.EXCERPT, sha=sha, path=path, bytes=len(out.encode("utf-8")))
    status = "OK" if not probs else "PROBLEM " + "; ".join(probs)
    ok_all &= not probs
    print(f"{lang}: {status}  len={len(out)} title={len(m.SEO_TITLE)} desc={len(m.SEO_DESC)}")
json.dump(meta, open(f"{HERE}/meta.json", "w"), ensure_ascii=False, indent=1)
print("ALL OK" if ok_all else "FIX NEEDED")
