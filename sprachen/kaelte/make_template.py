import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/myth-check-cold-weather-sick/"
DE_URL = "https://medizin-aktuell.eu/mythos-check-kaelte-krank/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# 1) EN-Lexikon-Links bleiben EN, Hinweis "(auf Englisch)" dahinter
rep1('<a href="/en/medical-encyclopedia/r/#rhinoviruses">rhinoviruses</a>',
     '<a href="/en/medical-encyclopedia/r/#rhinoviruses">rhinoviruses</a> [[in_en]]')
rep1('<a href="/en/medical-encyclopedia/c/#common-cold">common cold</a>',
     '<a href="/en/medical-encyclopedia/c/#common-cold">common cold</a> [[in_en]]')
# 2) Antibiotika-Mythos-Check -> Beitrag derselben Sprache (URL je Sprache im Build)
rep1('<a href="https://medizin-aktuell.eu/en/myth-check-antibiotics-cold/">', '<a href="[[url_antibiotics]]">')
# 3) Hinweis auf EN- und DE-Fassung vor den FAQ
rep1('myth check on antibiotics</a>.</p>\n<section class="ma-faq">',
     'myth check on antibiotics</a>.</p>\n'
     f'<p>[[versions_pre]] <a href="{EN_URL}">[[versions_en]]</a> [[versions_mid]] <a href="{DE_URL}">[[versions_de]]</a>.</p>\n<section class="ma-faq">')

work = src
segs = {}
order = []
def sub(m):
    txt = m.group(1)
    if not re.search(r'[A-Za-z]', txt):
        return m.group(0)
    core = txt.strip()
    lead = txt[:len(txt) - len(txt.lstrip())]
    trail = txt[len(txt.rstrip()):]
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:;·]+)+', core):
        return m.group(0)
    mm = re.match(r'((?:\[\[\w+\]\][\s.:;·,]*)+)', core)
    pre = ""
    if mm:
        pre = mm.group(1); core = core[len(pre):]
    mm2 = re.search(r'((?:[\s.:;·,]*\[\[\w+\]\])+)$', core)
    post = ""
    if mm2:
        post = mm2.group(1); core = core[:len(core) - len(post)]
    key = f"s{len(order)+1}"
    order.append(key)
    segs[key] = core
    return ">" + lead + pre + f"[[{key}]]" + post + trail + "<"
tpl = re.sub(r'>([^<]+)<', sub, work)

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
open(f"{HERE}/en_src.html", "w", encoding="utf-8").write(src)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<[^>]+>', ' ', tpl)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
