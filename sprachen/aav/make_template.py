import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/aav-or-lentiviral-vector/"
DE_URL = "https://medizin-aktuell.eu/aav-oder-lentivirus/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# same-language targets (all four exist in all 8 languages)
rep1('<li><a href="https://medizin-aktuell.eu/en/in-vivo-or-ex-vivo-gene-therapy/">In vivo or ex vivo gene therapy? The differences</a></li>',
     '<li><a href="[[url_invivo]]">[[invivo_title]]</a></li>')
rep1('<li><a href="https://medizin-aktuell.eu/en/gene-therapy-gene-editing-overview/">Gene therapy and gene editing in 2026: an overview</a></li>',
     '<li><a href="[[url_overview]]">[[overview_title]]</a></li>')
rep1('<li><a href="https://medizin-aktuell.eu/en/gene-therapy-or-cell-therapy/">Gene therapy or cell therapy?</a></li>',
     '<li><a href="[[url_cell]]">[[cell_title]]</a></li>')
rep1('<li><a href="https://medizin-aktuell.eu/en/crispr-or-base-editing/">CRISPR-Cas9 or base editing?</a></li>',
     '<li><a href="[[url_crispr]]">[[crispr_title]]</a></li>')
# hub link → EN with hint
rep1('siRNA or antisense oligonucleotide? RNA medicines compared</a>',
     'siRNA or antisense oligonucleotide? RNA medicines compared</a> [[in_en]]')
# EN/DE version links appended to the list
rep1('<li><a href="[[url_crispr]]">[[crispr_title]]</a></li>\n</ul>',
     f'<li><a href="[[url_crispr]]">[[crispr_title]]</a></li>\n<li><a href="{EN_URL}">[[version_en]]</a></li>\n<li><a href="{DE_URL}">[[version_de]]</a></li>\n</ul>')
assert src.count("[[in_en]]") == 1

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
