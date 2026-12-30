import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/435-million-dollars-for-younger-liver-cells-newlimit-bets-on-mrna-reprogramming/"
DE_URL = "https://medizin-aktuell.eu/435-millionen-dollar-fuer-juengere-leberzellen-newlimit-setzt-auf-mrna-reprogrammierung/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# all internal links are EN-only (no translations exist) → hint after each
links = [
 'partial reprogramming</a>',
 'lipid nanoparticles</a>',
 'fatty liver disease</a>',
 'mRNA vaccine or gene therapy?</a>',
 'Longevity in 2026 – what research really shows</a>',
]
for s in links:
    rep1(s, s + ' [[in_en]]')
rep1('Longevity in 2026 – what research really shows</a> [[in_en]]</p>',
     f'Longevity in 2026 – what research really shows</a> [[in_en]] · <a href="{EN_URL}">[[version_en]]</a> · <a href="{DE_URL}">[[version_de]]</a></p>')
assert src.count("[[in_en]]") == 5
H = {}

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
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:;·›,()]+)+', core):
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
segs.update(H); order += list(H)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<[^>]+>', ' ', tpl)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
