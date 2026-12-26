import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/i/iron-deficiency/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/e/eisenmangel/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# Crumb: encyclopedia link stays EN (label from ref), letter page dropped, term = page title
rep1('<p class="ma-lex-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/i/">I</a> › Iron deficiency</p>',
     '<p class="ma-lex-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# Inline EN links: hint after the link
rep1('<a href="/en/medical-encyclopedia/f/fatigue/">tiredness</a>,',
     '<a href="/en/medical-encyclopedia/f/fatigue/">tiredness</a> [[in_en]],')
rep1('<a href="/en/medical-encyclopedia/r/restless-legs-syndrome/">restless legs syndrome</a>.',
     '<a href="/en/medical-encyclopedia/r/restless-legs-syndrome/">restless legs syndrome</a> [[in_en]].')
rep1('<a href="/en/medical-encyclopedia/h/haemoglobin/">Haemoglobin</a> shows',
     '<a href="/en/medical-encyclopedia/h/haemoglobin/">Haemoglobin</a> [[in_en]] shows')
rep1('<a href="/en/medical-encyclopedia/a/anaemia/">anaemia</a> has already developed',
     '<a href="/en/medical-encyclopedia/a/anaemia/">anaemia</a> [[in_en]] has already developed')
# Same-language links: ferritin (encyclopedia page exists in every language), spinach myth check
rep1('<a href="/en/medical-encyclopedia/f/ferritin/">ferritin</a>, the protein',
     '<a href="[[url_ferritin]]">ferritin</a>, the protein')
rep1('<a href="/en/myth-check-spinach-iron/">spinach really contains a lot of iron</a>',
     '<a href="[[url_spinach]]">spinach really contains a lot of iron</a>')
# Read more: ferritin same language, anaemia + quiz EN with hint, German-version link -> EN + DE version
rep1('<p><strong>Read more:</strong> <a href="/en/medical-encyclopedia/f/ferritin/">Ferritin</a> · <a href="/en/medical-encyclopedia/a/anaemia/">Anaemia</a> · <a href="/en/medical-quiz/">Medical Quiz</a> · <a href="/medizin-lexikon/e/eisenmangel/">German version: Eisenmangel</a></p>',
     '<p><strong>Read more:</strong> <a href="[[url_ferritin]]">Ferritin</a> · <a href="/en/medical-encyclopedia/a/anaemia/">Anaemia [[in_en]]</a> · <a href="/en/medical-quiz/">Medical Quiz [[in_en]]</a> · '
     f'<a href="{EN_URL}">[[version_en]]</a> · <a href="{DE_URL}">[[version_de]]</a></p>')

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
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:;·›,]+)+', core):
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

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<[^>]+>', ' ', tpl)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
