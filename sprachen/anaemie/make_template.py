import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/a/anaemia/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/a/anamie/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# Style block and JSON-LD stay out of the segmentation
m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Anaemia: Causes, Haemoglobin Levels and Symptoms"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalCondition","name":"Anaemia","alternateName":["Anemia","Low haemoglobin"]}', '"about":{"@type":"MedicalCondition","name":"[[ld_about]]","alternateName":["[[ld_alt1]]","[[ld_alt2]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Anaemia"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 6, LD_T

# Crumb: encyclopedia link stays EN (label from ref), letter page dropped, term = page title
rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/a/">A</a> › Anaemia</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# Inline EN link: hint after the link
rep1('<a href="/en/medical-encyclopedia/f/full-blood-count/">full blood count</a>. The',
     '<a href="/en/medical-encyclopedia/f/full-blood-count/">full blood count</a> [[in_en]]. The')
# Inline same-language link: iron deficiency (encyclopedia page exists in every language)
rep1('the most common cause is <a href="/en/medical-encyclopedia/i/iron-deficiency/">iron deficiency</a>, for example',
     'the most common cause is <a href="[[url_eisenmangel]]">iron deficiency</a>, for example')
# Related terms chips
rep1('<li><a href="/?p=8600">Haemoglobin explained</a></li>', '<li><a href="/?p=8600">Haemoglobin explained [[in_en]]</a></li>')
rep1('<li><a href="/?p=15412">Iron deficiency explained</a></li>', '<li><a href="[[url_eisenmangel]]">Iron deficiency explained</a></li>')
rep1('<li><a href="/?p=6955">Full blood count explained</a></li>', '<li><a href="/?p=6955">Full blood count explained [[in_en]]</a></li>')
rep1('<li><a href="/?p=18604">Sickle cell disease</a></li>', '<li><a href="/?p=18604">Sickle cell disease [[in_en]]</a></li>')
rep1('<li><a href="/?p=6937">Deutsche Fassung</a></li>', f'<li><a href="{EN_URL}">[[version_en]]</a></li><li><a href="{DE_URL}">[[version_de]]</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/h/haemoglobin/">Haemoglobin</a></li>', '<li><a href="/en/medical-encyclopedia/h/haemoglobin/">Haemoglobin [[in_en]]</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency</a></li>', '<li><a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency [[in_en]]</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/f/ferritin/">Ferritin</a></li>', '<li><a href="[[url_ferritin]]">Ferritin</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/f/full-blood-count/">Full blood count</a></li>', '<li><a href="/en/medical-encyclopedia/f/full-blood-count/">Full blood count [[in_en]]</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/h/#haemolysis">Haemolysis</a></li>', '<li><a href="/en/medical-encyclopedia/h/#haemolysis">Haemolysis [[in_en]]</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/a/#anaemia-of-inflammation">Anaemia of inflammation</a></li>', '<li><a href="/en/medical-encyclopedia/a/#anaemia-of-inflammation">Anaemia of inflammation [[in_en]]</a></li>')
rep1('<li><a href="/en/medical-encyclopedia/a/#aplastic-anaemia">Aplastic anaemia</a></li>', '<li><a href="/en/medical-encyclopedia/a/#aplastic-anaemia">Aplastic anaemia [[in_en]]</a></li>')
# Quiz CTA (EN quiz): hint at the end of the sentence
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
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:;·›]+)+', core):
        return m.group(0)
    mm = re.match(r'((?:\[\[\w+\]\][\s.:;·›,]*)+)', core)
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
