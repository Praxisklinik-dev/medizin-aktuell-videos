import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/casgevy-charite-first-patient-germany/"
DE_URL = "https://medizin-aktuell.eu/casgevy-charite-erster-patient-deutschland/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# same-language targets: gene therapy overview + Casgevy children post (exist in all 8 languages)
rep1('<a href="/en/gene-therapy-gene-editing-overview/">Gene therapy and gene editing – an overview</a>',
     '<a href="[[url_overview]]">[[overview_title]]</a>')
rep1('<a href="https://medizin-aktuell.eu/en/casgevy-first-crispr-therapy-now-also-approved-for-children-aged-two-and-over/">',
     '<a href="[[url_kinder]]">')
# EN-only links → hint
links = [
 'Gene therapy or stem cell transplant?</a>',
 'Lonvo-z: gene editing inside the body</a>',
 'Base and prime editing reach the clinic</a>',
 'Encyclopedia: CRISPR-Cas9</a>',
 'Encyclopedia: Thalassaemia</a>',
 'Encyclopedia: Sickle cell anaemia</a>',
 'In vivo or ex vivo gene therapy?</a>',
]
for s in links:
    rep1(s, s + ' [[in_en]]')
rep1('In vivo or ex vivo gene therapy?</a> [[in_en]]</p>',
     f'In vivo or ex vivo gene therapy?</a> [[in_en]] · <a href="{EN_URL}">[[version_en]]</a> · <a href="{DE_URL}">[[version_de]]</a></p>')
assert src.count("[[in_en]]") == 7
# mixed-markup sentences → one key each (translators may use <strong>/<em> inside these only)
H = {
 "h1": '<strong>Gene scissors in the lab:</strong> CRISPR/Cas9 switches off a genetic switch (<em>BCL11A</em>) in these cells. As a result, they produce fetal haemoglobin again – the form we have before birth, which can compensate for the defect.',
 "h2": 'Casgevy (exa-cel) is a gene therapy made from the patient\'s own blood stem cells. In the lab, the CRISPR/Cas9 gene scissors switch off the <em>BCL11A</em> switch. The cells then produce fetal haemoglobin again, which can compensate for the defect in beta thalassaemia and sickle cell disease.',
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
