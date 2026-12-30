import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/leukaemia-or-lymphoma/"
DE_URL = "https://medizin-aktuell.eu/leukaemie-oder-lymphom/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# same-language target (exists in all 8 languages): gene therapy or cell therapy
rep1('<a href="https://medizin-aktuell.eu/en/gene-therapy-or-cell-therapy/">Gene therapy or cell therapy?</a>',
     '<a href="[[url_zell]]">[[zell_title]]</a>')
# links → EN with hint
links = [
 'Leukaemia in the Medical Encyclopedia</a>',
 'Lymphoma in the Medical Encyclopedia</a>',
 'Multiple myeloma</a>',
 'CAR-T or stem cell transplant? Two routes against blood cancer</a>',
]
for s in links:
    rep1(s, s + ' [[in_en]]')
rep1('[[zell_title]]</a></li>\n</ul>',
     f'[[zell_title]]</a></li>\n<li><a href="{EN_URL}">[[version_en]]</a></li>\n<li><a href="{DE_URL}">[[version_de]]</a></li>\n</ul>')
assert src.count("[[in_en]]") == 4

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
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:;·›,()–]+)+', core):
        return m.group(0)
    mm = re.match(r'((?:\[\[\w+\]\][\s.:;·›,()]*)+)', core)
    pre = ""
    if mm:
        pre = mm.group(1); core = core[len(pre):]
    mm2 = re.search(r'((?:[\s.:;·,]*\[\[\w+\]\][.:;,]*)+)$', core)
    post = ""
    if mm2:
        post = mm2.group(1); core = core[:len(core) - len(post)]
    parts = re.split(r'(\s*\[\[\w+\]\][.:;,]*\s*)', core)
    outp = ""
    for i, part in enumerate(parts):
        if i % 2 == 1:
            outp += part; continue
        key = f"s{len(order)+1}"
        order.append(key)
        segs[key] = part
        outp += f"[[{key}]]"
    return ">" + lead + pre + outp + post + trail + "<"
tpl = re.sub(r'>([^<]+)<', sub, work)

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<[^>]+>', ' ', tpl)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
