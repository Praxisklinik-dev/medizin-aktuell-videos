import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/sirna-or-antisense-oligonucleotide/"
DE_URL = "https://medizin-aktuell.eu/sirna-oder-antisense/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# same-language targets (exist in all 8 languages)
rep1('<li><a href="https://medizin-aktuell.eu/en/gene-therapy-gene-editing-overview/">Gene therapy and gene editing in 2026: an overview</a></li>',
     '<li><a href="[[url_overview]]">[[overview_title]]</a></li>')
rep1('<li><a href="https://medizin-aktuell.eu/en/aav-or-lentiviral-vector/">AAV or lentivirus? Gene carriers compared</a></li>',
     '<li><a href="[[url_aav]]">[[aav_title]]</a></li>')
# EN-only targets → hint
rep1('Amyloidosis in the medical encyclopedia</a> and <a href="https://medizin-aktuell.eu/en/medical-encyclopedia/m/muscular-dystrophy/">muscular dystrophy</a></li>',
     'Amyloidosis in the medical encyclopedia</a> [[in_en]] and <a href="https://medizin-aktuell.eu/en/medical-encyclopedia/m/muscular-dystrophy/">muscular dystrophy</a> [[in_en]]</li>')
rep1('Gene therapy or splicing modifier? Three routes in spinal muscular atrophy</a>',
     'Gene therapy or splicing modifier? Three routes in spinal muscular atrophy</a> [[in_en]]')
# EN/DE version links appended to the list
rep1('muscular dystrophy</a> [[in_en]]</li>\n</ul>',
     f'muscular dystrophy</a> [[in_en]]</li>\n<li><a href="{EN_URL}">[[version_en]]</a></li>\n<li><a href="{DE_URL}">[[version_de]]</a></li>\n</ul>')
assert src.count("[[in_en]]") == 3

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
