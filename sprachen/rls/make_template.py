import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/r/restless-legs-syndrome/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/r/restless-legs-syndrom/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Restless Legs Syndrome: Causes, Diagnosis and Treatment"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalCondition","name":"Restless legs syndrome","alternateName":["RLS","Willis-Ekbom disease"]}', '"about":{"@type":"MedicalCondition","name":"[[ld_about]]","alternateName":["RLS","[[ld_alt2]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Restless legs syndrome"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 5, LD_T

rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/r/">R</a> › Restless legs syndrome</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# inline links → EN with hint
for old in ['<a href="/en/medical-encyclopedia/p/#periodic-limb-movements-in-sleep">periodic limb movements</a>',
            '<a href="/en/medical-encyclopedia/i/#insomnia">insomnia</a>',
            '<a href="/en/medical-encyclopedia/k/kidney-failure/">kidney failure</a>',
            '<a href="/en/medical-encyclopedia/d/#dialysis">dialysis</a>',
            '<a href="/en/medical-encyclopedia/p/polysomnography/">polysomnography</a>',
            '<a href="/en/medical-encyclopedia/s/#sleep-hygiene">sleep hygiene</a>']:
    rep1(old, old.replace('</a>', '</a> [[in_en]]', 1))
# inline links → same-language pages
rep1('<a href="/en/medical-encyclopedia/i/iron-deficiency/">iron deficiency</a>', '<a href="[[url_eisenmangel]]">iron deficiency</a>')
rep1('<a href="/en/medical-encyclopedia/f/ferritin/">ferritin</a>', '<a href="[[url_ferritin]]">ferritin</a>')
# drug cluster: one hint for all links of the sentence
rep1('<a href="/en/medical-encyclopedia/o/opioids/">opioids</a> in severe cases.',
     '<a href="/en/medical-encyclopedia/o/opioids/">opioids</a> in severe cases [[links_en]].')
# related chips
rep1('<li><a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency</a></li>', '<li><a href="[[url_eisenmangel]]">Iron deficiency</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/f/ferritin/">Ferritin</a></li>', '<li><a href="[[url_ferritin]]">Ferritin</a></li>')
for old in ['<li><a href="/en/medical-encyclopedia/p/#periodic-limb-movements-in-sleep">Periodic limb movements in sleep</a></li>',
            '<li><a href="/en/medical-encyclopedia/i/#insomnia">Insomnia</a></li>',
            '<li><a href="/en/medical-encyclopedia/d/#dopamine-agonists">Dopamine agonists</a></li>',
            '<li><a href="/en/medical-encyclopedia/p/pregabalin/">Pregabalin</a></li>',
            '<li><a href="/en/medical-encyclopedia/p/polysomnography/">Polysomnography</a></li>']:
    rep1(old, old.replace('</a></li>', ' [[in_en]]</a></li>'))
rep1('<li><a href="/en/medical-encyclopedia/s/#sleep-hygiene">Sleep hygiene</a></li></ul>',
     '<li><a href="/en/medical-encyclopedia/s/#sleep-hygiene">Sleep hygiene [[in_en]]</a></li>'
     f'<li><a href="{EN_URL}">[[version_en]]</a></li><li><a href="{DE_URL}">[[version_de]]</a></li></ul>')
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
