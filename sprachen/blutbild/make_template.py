import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/f/full-blood-count/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/b/blutbild/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Full Blood Count (CBC): Values Explained Simply"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalTest","name":"Full blood count","alternateName":["Complete blood count","CBC","Blood count"]}', '"about":{"@type":"MedicalTest","name":"[[ld_about]]","alternateName":["[[ld_alt1]]","CBC","[[ld_alt3]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Full blood count"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 6, LD_T

rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/f/">F</a> › Full blood count</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# inline EN link: hint after the link
old = '<a href="/en/medical-encyclopedia/e/#erythrocytes-red-blood-cells">red blood cells</a>'
rep1(old, old.replace('</a>', '</a> [[in_en]]', 1))
# related chips
rep1('<li><a href="/?p=8600">Haemoglobin explained</a></li>', '<li><a href="[[url_haemoglobin]]">Haemoglobin explained</a></li>')
rep1('<li><a href="/?p=8636">White blood cell count explained</a></li>', '<li><a href="/?p=8636">White blood cell count explained [[in_en]]</a></li>')
rep1('<li><a href="/?p=17831">Thrombocytopenia</a></li>', '<li><a href="/?p=17831">Thrombocytopenia [[in_en]]</a></li>')
rep1('<li><a href="/?p=6943">Anaemia explained</a></li>', '<li><a href="[[url_anaemie]]">Anaemia explained</a></li>')
rep1('<li><a href="/?p=6949">Deutsche Fassung</a></li>', f'<li><a href="{EN_URL}">[[version_en]]</a></li><li><a href="{DE_URL}">[[version_de]]</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/h/haemoglobin/">Haemoglobin</a></li>', '<li><a href="[[url_haemoglobin]]">Haemoglobin</a></li>')
for old in ['<li><a href="/en/medical-encyclopedia/h/#haematocrit">Haematocrit</a></li>',
            '<li><a href="/en/medical-encyclopedia/e/#erythrocytes-red-blood-cells">Erythrocytes (red blood cells)</a></li>',
            '<li><a href="/en/medical-encyclopedia/b/#blood-smear">Blood smear</a></li>',
            '<li><a href="/en/medical-encyclopedia/e/#eosinophils">Eosinophils</a></li>',
            '<li><a href="/en/medical-encyclopedia/b/#basophils">Basophils</a></li>']:
    rep1(old, old.replace('</a></li>', ' [[in_en]]</a></li>'))
rep1('<li><a href="/en/medical-encyclopedia/a/anaemia/">Anaemia</a></li>', '<li><a href="[[url_anaemie]]">Anaemia</a></li>')
rep1('from beginner to exam level.</p><a class="ma-btn" href="/en/medical-quiz/">',
     'from beginner to exam level [[in_en]].</p><a class="ma-btn" href="/en/medical-quiz/">')
rep1('High monocyte count – what does it mean?</a></p>',
     'High monocyte count – what does it mean?</a> [[in_en]]</p>')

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
