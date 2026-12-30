import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/casgevy-first-crispr-therapy-now-also-approved-for-children-aged-two-and-over/"
DE_URL = "https://medizin-aktuell.eu/casgevy-crispr-kinder-ab-zwei-jahren/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# same-language target: gene therapy overview (exists in all 8 languages)
rep1('<a href="/en/gene-therapy-gene-editing-overview/">Gene therapy and gene editing – an overview</a>',
     '<a href="[[url_overview]]">[[overview_title]]</a>')
# EN-only links → hint
links = [
 'In vivo or ex vivo gene therapy?</a>',
 'sickle cell anaemia</a>',
 'Charité treats first patient with Casgevy outside a trial</a>',
 'Lonvo-z: gene editing inside the body</a>',
 'Encyclopedia: CRISPR-Cas9</a>',
 'Encyclopedia: Thalassaemia</a>',
]
for s in links:
    rep1(s, s + ' [[in_en]]')
rep1('Encyclopedia: Thalassaemia</a> [[in_en]]</p>',
     f'Encyclopedia: Thalassaemia</a> [[in_en]] · <a href="{EN_URL}">[[version_en]]</a> · <a href="{DE_URL}">[[version_de]]</a></p>')
assert src.count("[[in_en]]") == 6
# mixed-markup sentences → one key each (translators may use <strong>/<em> inside these only)
H = {
 "h1": 'Both diseases are caused by defects in the gene for adult haemoglobin. Casgevy uses a clever detour: blood-forming stem cells are taken from the patients. In the laboratory, CRISPR-Cas9 switches off a genetic switch (<em>BCL11A</em>) that normally stops the production of fetal haemoglobin after birth. After conditioning chemotherapy, the patients receive their modified cells back – and produce fetal haemoglobin again, which takes over the function of the defective adult haemoglobin.',
 "h2": 'Casgevy is now approved in <strong>39 countries</strong> in North America, Europe and the Middle East.',
 "h3": 'In <strong>Germany</strong>, reimbursement for patients aged twelve and over was achieved in May 2026.',
 "h4": 'The list price in the USA is around <strong>2.2 million US dollars</strong>.',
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
