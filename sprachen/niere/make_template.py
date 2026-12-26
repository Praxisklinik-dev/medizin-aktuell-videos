import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/k/kidney-failure/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/n/niereninsuffizienz/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Kidney Failure: Stages, Causes, Symptoms and Treatment"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalCondition","name":"Kidney failure","alternateName":["Renal insufficiency","Chronic kidney disease"]}', '"about":{"@type":"MedicalCondition","name":"[[ld_about]]","alternateName":["[[ld_alt1]]","[[ld_alt2]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Kidney failure"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 6, LD_T

rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/k/">K</a> › Kidney failure</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# related chips → EN with hint inside the chip
for old in ['<li><a href="/en/medical-encyclopedia/e/egfr/">eGFR</a></li>',
            '<li><a href="/en/medical-encyclopedia/c/creatinine/">Creatinine</a></li>',
            '<li><a href="/en/medical-encyclopedia/d/#dialysis">Dialysis</a></li>',
            '<li><a href="/en/medical-encyclopedia/p/proteinuria/">Proteinuria</a></li>',
            '<li><a href="/en/medical-encyclopedia/k/#kidney-transplantation">Kidney transplantation</a></li>',
            '<li><a href="/en/medical-encyclopedia/d/#diabetes-mellitus">Diabetes mellitus</a></li>',
            '<li><a href="/en/medical-encyclopedia/h/#hypertension">Hypertension</a></li>',
            '<li><a href="/en/medical-encyclopedia/p/potassium/">Potassium</a></li>']:
    rep1(old, old.replace('</a></li>', ' [[in_en]]</a></li>'))
# inline links → EN with hint (no translations of these terms exist yet)
for old in ['<a href="/en/medical-encyclopedia/e/egfr/">eGFR</a>',
            '<a href="/en/medical-encyclopedia/p/proteinuria/">proteinuria</a>',
            '<a href="/en/medical-encyclopedia/d/#diabetes-mellitus">diabetes mellitus</a>',
            '<a href="/en/medical-encyclopedia/h/#hypertension">hypertension</a>',
            '<a href="/en/medical-encyclopedia/n/nsaids/">NSAIDs</a>',
            '<a href="/en/medical-encyclopedia/c/creatinine/">creatinine</a>',
            '<a href="/en/medical-encyclopedia/p/potassium/">potassium</a>',
            '<a href="/en/medical-encyclopedia/a/ace-inhibitor/">ACE inhibitors</a>',
            '<a href="/en/medical-encyclopedia/d/#dialysis">dialysis</a>',
            '<a href="/en/medical-encyclopedia/k/#kidney-transplantation">kidney transplant</a>',
            '<a href="/en/medical-encyclopedia/p/proteinuria/">Proteinuria</a>',
            '<a href="/en/medical-encyclopedia/u/urea/">Urea</a>',
            '<a href="/en/medical-encyclopedia/h/haematuria/">Haematuria</a>']:
    rep1(old, old.replace('</a>', '</a> [[in_en]]', 1))
# read-more: German version link → EN + DE version
rep1(' and the <a href="/medizin-lexikon/n/niereninsuffizienz/">German version of this page</a>.</p>',
     f', <a href="{EN_URL}">[[version_en]]</a> and <a href="{DE_URL}">[[version_de]]</a>.</p>')
rep1('from beginner to exam level.</p><a class="ma-btn" href="/en/medical-quiz/">',
     'from beginner to exam level [[in_en]].</p><a class="ma-btn" href="/en/medical-quiz/">')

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
tpl = tpl.replace("[[STYLE]]\n", STYLE).replace("[[LD]]", LD_T)

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<style.*?</style>', ' ', tpl, flags=re.S)
txt = re.sub(r'<script.*?</script>', ' ', txt, flags=re.S)
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
