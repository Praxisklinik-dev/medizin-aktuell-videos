import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/f/ferritin/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/f/ferritin/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# Style block and JSON-LD stay out of the segmentation
m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Ferritin: Normal Range, Low and High Levels Explained"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalTest","name":"Ferritin","alternateName":["Serum ferritin"]}', '"about":{"@type":"MedicalTest","name":"[[ld_about]]","alternateName":["[[ld_alt]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Ferritin"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 5, LD_T

# Crumb: encyclopedia link stays EN (label from ref), letter page dropped, term = page title
rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/f/">F</a> › Ferritin</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# Inline EN links: hint after the link
rep1('<a href="/en/medical-encyclopedia/i/iron-deficiency/">iron deficiency</a>.</p>',
     '<a href="/en/medical-encyclopedia/i/iron-deficiency/">iron deficiency</a> [[in_en]].</p>')
rep1('<a href="/en/medical-encyclopedia/h/haemochromatosis/">haemochromatosis</a>, where',
     '<a href="/en/medical-encyclopedia/h/haemochromatosis/">haemochromatosis</a> [[in_en]], where')
# Read more: EN links with hint, German-version link -> EN + DE version
rep1('<p><strong>Read more:</strong> <a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency</a> · <a href="/en/medical-encyclopedia/a/anaemia/">Anaemia</a> · <a href="/en/medical-encyclopedia/r/restless-legs-syndrome/">Restless legs syndrome</a> · <a href="/medizin-lexikon/f/ferritin/">German version: Ferritin</a></p>',
     '<p><strong>Read more:</strong> <a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency [[in_en]]</a> · <a href="/en/medical-encyclopedia/a/anaemia/">Anaemia [[in_en]]</a> · <a href="/en/medical-encyclopedia/r/restless-legs-syndrome/">Restless legs syndrome [[in_en]]</a> · '
     f'<a href="{EN_URL}">[[version_en]]</a> · <a href="{DE_URL}">[[version_de]]</a></p>')
# Related terms chips: hint inside link text
for a in ['<a href="/en/medical-encyclopedia/i/iron-deficiency/">Iron deficiency</a></li>',
          '<a href="/en/medical-encyclopedia/i/#iron-metabolism">Iron metabolism</a>',
          '<a href="/en/medical-encyclopedia/h/haemochromatosis/">Haemochromatosis</a>',
          '<a href="/en/medical-encyclopedia/a/anaemia/">Anaemia</a></li>',
          '<a href="/en/medical-encyclopedia/h/haemoglobin/">Haemoglobin</a>',
          '<a href="/en/medical-encyclopedia/f/#ferritin-index">Ferritin index</a>',
          '<a href="/en/medical-encyclopedia/h/#hepcidin">Hepcidin</a>']:
    rep1(a, a.replace('</a>', ' [[in_en]]</a>'))
# Quiz CTA (EN quiz): hint at the end of the sentence
rep1('from beginner to exam level.</p><a class="ma-btn" href="/en/medical-quiz/">',
     'from beginner to exam level [[in_en]].</p><a class="ma-btn" href="/en/medical-quiz/">')
# Hub link (EN page)
rep1('What it means and what you can do</a></p>', 'What it means and what you can do</a> [[in_en]]</p>')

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
    mm2 = re.search(r'((?:[\s.:;·,]*\[\[\w+\]\])+)$', core)
    post = ""
    if mm2:
        post = mm2.group(1); core = core[:len(core) - len(post)]
    key = f"s{len(order)+1}"
    order.append(key)
    segs[key] = core
    return ">" + lead + pre + f"[[{key}]]" + post + trail + "<"
tpl = re.sub(r'>([^<]+)<', sub, work)
tpl = tpl.replace("[[STYLE]]\n", STYLE).replace("[[LD]]", LD_T)
src_out = src.replace("[[STYLE]]\n", STYLE).replace("[[LD]]", LD)

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
open(f"{HERE}/en_src.html", "w", encoding="utf-8").write(src_out)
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
