import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/base-prime-epigenetic-editing-clinic-2026/"
DE_URL = "https://medizin-aktuell.eu/base-editing-prime-editing-klinik-2026/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# same-language targets: gene therapy overview, Baby KJ post, CRISPR-or-base-editing page (all exist in 8 languages)
rep1('<a href="/en/gene-therapy-gene-editing-overview/">Gene therapy and gene editing – an overview</a>',
     '<a href="[[url_overview]]">[[overview_title]]</a>')
rep1('<a href="https://medizin-aktuell.eu/en/tailor-made-gene-scissors-how-baby-kj-is-changing-the-approval-of-rare-disease-therapies/">Tailor-made gene scissors: Baby KJ</a>',
     '<a href="[[url_babykj]]">Tailor-made gene scissors: Baby KJ</a>')
rep1('<a href="https://medizin-aktuell.eu/en/crispr-or-base-editing/">CRISPR-Cas9 or base editing? The difference compared</a>',
     '<a href="[[url_crispr]]">[[crispr_title]]</a>')
# EN-only links → hint
for s in ['Sickle cell disease in the encyclopedia</a>', "Wilson's disease in the encyclopedia</a>", 'Base editor lowers LDL cholesterol</a>', 'Encyclopedia: Base editing</a>']:
    rep1(s, s + ' [[in_en]]')
rep1('Encyclopedia: Base editing</a> [[in_en]]</p>',
     f'Encyclopedia: Base editing</a> [[in_en]] · <a href="{EN_URL}">[[version_en]]</a> · <a href="{DE_URL}">[[version_de]]</a></p>')
assert src.count("[[in_en]]") == 4
# mixed-markup sentences → one key each (translators may use <em> inside these only)
H = {
 "h1": 'The base editor BEAM-301 is designed to correct a common mutation (R83C in the <em>G6PC1</em> gene) directly in the liver – with a single infusion.',
 "h2": 'It is designed to permanently repair the most common Wilson mutation in Europe and North America (H1069Q in the <em>ATP7B</em> gene) in liver cells.',
 "h3": 'In facioscapulohumeral muscular dystrophy (FSHD), a gene called <em>DUX4</em> is active in muscle cells even though it should be silent there. The therapy EPI-321 delivers a tool to the muscles that switches <em>DUX4</em> off without cutting the DNA.',
 "h4": 'How quickly such tools can be adapted was shown in 2025 by the case of an infant in Philadelphia with severe CPS1 deficiency, a very rare disorder of the urea cycle: within about six months of diagnosis, a team developed a base editor tailored to his mutation (published in the <em>New England Journal of Medicine</em>).',
 "h5": 'First results from 31 treated patients were published in the <em>New England Journal of Medicine</em> in April 2026.',
}
for k, v in H.items():
    rep1(v, f"[[{k}]]")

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
