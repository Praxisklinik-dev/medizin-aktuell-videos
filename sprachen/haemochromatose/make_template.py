import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/h/haemochromatosis/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/h/hamochromatose/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Haemochromatosis: Causes, Diagnosis and Treatment"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalCondition","name":"Haemochromatosis","alternateName":["Hereditary haemochromatosis","Iron overload"]}', '"about":{"@type":"MedicalCondition","name":"[[ld_about]]","alternateName":["[[ld_alt1]]","[[ld_alt2]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Haemochromatosis"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 6, LD_T

rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/h/">H</a> › Haemochromatosis</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# inline EN links: hint after each link
for old in ['<a href="/en/medical-encyclopedia/l/liver-function-tests/">liver function tests</a>',
            '<a href="/en/medical-encyclopedia/d/#diabetes-mellitus">diabetes</a>',
            '<a href="/en/medical-encyclopedia/l/liver-cirrhosis/">liver cirrhosis</a> or',
            '<a href="/en/medical-encyclopedia/i/#iron-overload-cardiomyopathy">iron overload cardiomyopathy</a>',
            '<a href="/en/medical-encyclopedia/t/thalassaemia/">thalassaemia</a>',
            '<a href="/en/medical-encyclopedia/t/#transferrin-saturation">Transferrin saturation</a> shows',
            '<a href="/en/medical-encyclopedia/g/#genetic-testing">genetic test</a>',
            '<a href="/en/medical-encyclopedia/l/#liver-biopsy">liver biopsy</a>',
            '<a href="/en/medical-encyclopedia/p/#phlebotomy-bloodletting">phlebotomy</a>',
            '<a href="/en/medical-encyclopedia/d/#deferasirox">deferasirox</a>',
            '<a href="/en/medical-encyclopedia/l/liver-cancer-hepatocellular-carcinoma/">liver cancer</a>']:
    rep1(old, old.replace('</a>', '</a> [[in_en]]', 1))
# inline same-language link: Ferritin (diagnosis paragraph)
rep1('<a href="/en/medical-encyclopedia/f/ferritin/">Ferritin</a> reflects', '<a href="[[url_ferritin]]">Ferritin</a> reflects')
# related chips
rep1('<li><a href="/en/medical-encyclopedia/f/ferritin/">Ferritin</a></li>', '<li><a href="[[url_ferritin]]">Ferritin</a></li>')
for old in ['<li><a href="/en/medical-encyclopedia/t/#transferrin-saturation">Transferrin saturation</a></li>',
            '<li><a href="/en/medical-encyclopedia/p/#phlebotomy-bloodletting">Phlebotomy</a></li>',
            '<li><a href="/en/medical-encyclopedia/l/liver-cirrhosis/">Liver cirrhosis</a></li>',
            '<li><a href="/en/medical-encyclopedia/l/liver-function-tests/">Liver function tests</a></li>',
            '<li><a href="/en/medical-encyclopedia/i/#iron-overload-cardiomyopathy">Iron overload cardiomyopathy</a></li>',
            '<li><a href="/en/medical-encyclopedia/g/#genetic-testing">Genetic testing</a></li>']:
    rep1(old, old.replace('</a></li>', ' [[in_en]]</a></li>'))
rep1('<li><a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency</a></li>',
     f'<li><a href="[[url_eisenmangel]]">Iron deficiency</a></li><li><a href="{EN_URL}">[[version_en]]</a></li><li><a href="{DE_URL}">[[version_de]]</a></li>')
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
