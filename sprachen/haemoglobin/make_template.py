import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/h/haemoglobin/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/h/hamoglobin/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Haemoglobin (Hb): Normal Range, Low and High Levels Explained"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalTest","name":"Haemoglobin","alternateName":["Hb","Hemoglobin"]}', '"about":{"@type":"MedicalTest","name":"[[ld_about]]","alternateName":["Hb","[[ld_alt2]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Haemoglobin"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 5, LD_T

rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/h/">H</a> › Haemoglobin</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# inline EN links: hint after each link
for old in ['<a href="/en/medical-encyclopedia/f/full-blood-count/">full blood count</a>',
            '<a href="/en/medical-encyclopedia/h/#haemolysis">haemolysis</a>']:
    rep1(old, old.replace('</a>', '</a> [[in_en]]', 1))
# inline same-language links
rep1('<a href="/en/medical-encyclopedia/a/anaemia/">anaemia</a>. The', '<a href="[[url_anaemie]]">anaemia</a>. The')
rep1('<a href="/en/medical-encyclopedia/i/iron-deficiency/">iron deficiency</a>, for', '<a href="[[url_eisenmangel]]">iron deficiency</a>, for')
# related chips
rep1('<li><a href="/?p=6943">Anaemia explained</a></li>', '<li><a href="[[url_anaemie]]">Anaemia explained</a></li>')
rep1('<li><a href="/?p=6955">Full blood count explained</a></li>', '<li><a href="/?p=6955">Full blood count explained [[in_en]]</a></li>')
rep1('<li><a href="/?p=15412">Iron deficiency explained</a></li>', '<li><a href="[[url_eisenmangel]]">Iron deficiency explained</a></li>')
rep1('<li><a href="/?p=6940">Ferritin</a></li>', '<li><a href="[[url_ferritin]]">Ferritin</a></li>')
rep1('<li><a href="/?p=8593">Deutsche Fassung</a></li>', f'<li><a href="{EN_URL}">[[version_en]]</a></li><li><a href="{DE_URL}">[[version_de]]</a></li>')
for old in ['<li><a href="/en/medical-encyclopedia/h/#haematocrit">Haematocrit</a></li>',
            '<li><a href="/en/medical-encyclopedia/e/#erythrocytes-red-blood-cells">Erythrocytes (red blood cells)</a></li>',
            '<li><a href="/en/medical-encyclopedia/f/full-blood-count/">Full blood count</a></li>',
            '<li><a href="/en/medical-encyclopedia/h/#haemolysis">Haemolysis</a></li>']:
    rep1(old, old.replace('</a></li>', ' [[in_en]]</a></li>'))
rep1('<li><a href="/en/medical-encyclopedia/a/anaemia/">Anaemia</a></li>', '<li><a href="[[url_anaemie]]">Anaemia</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency</a></li>', '<li><a href="[[url_eisenmangel]]">Iron deficiency</a></li>')
rep1('from beginner to exam level.</p><a class="ma-btn" href="/en/medical-quiz/">',
     'from beginner to exam level [[in_en]].</p><a class="ma-btn" href="/en/medical-quiz/">')
rep1('Haemoglobin 11 – is that normal? What it means and what you can do</a></p>',
     'Haemoglobin 11 – is that normal? What it means and what you can do</a> [[in_en]]</p>')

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
    key = f"s{len(order)+1}"
    order.append(key)
    segs[key] = core
    return ">" + lead + pre + f"[[{key}]]" + post + trail + "<"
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
