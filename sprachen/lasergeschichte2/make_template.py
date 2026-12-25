import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/history-of-the-laser-2-first-medical-lasers/"
DE_URL = "https://medizin-aktuell.eu/geschichte-des-lasers-2-erste-laser-medizin/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# 1) Interne Links -> EN mit Hinweis "(auf Englisch)"
rep1('<a href="/en/laser-medicine/laser-eye-surgery/">Laser eye surgery</a>.</p>',
     '<a href="/en/laser-medicine/laser-eye-surgery/">Laser eye surgery</a> [[in_en]].</p>')
rep1('<a href="/en/medical-encyclopedia/d/diabetic-retinopathy/">diabetic retinopathy</a> today.',
     '<a href="/en/medical-encyclopedia/d/diabetic-retinopathy/">diabetic retinopathy</a> [[in_en]] today.')
rep1('<a href="/en/laser-medicine/how-lasers-work/">How lasers work</a>; today',
     '<a href="/en/laser-medicine/how-lasers-work/">How lasers work</a> [[in_en]]; today')
rep1('<a href="/en/laser-medicine/vascular-laser/">Vascular laser</a>.</p>',
     '<a href="/en/laser-medicine/vascular-laser/">Vascular laser</a> [[in_en]].</p>')
rep1('Continue to Part 3: The breakthrough – selective photothermolysis</a></p>',
     'Continue to Part 3: The breakthrough – selective photothermolysis</a> [[all_en]]</p>')
rep1('<a href="/en/laser-medicine/how-lasers-work/">How lasers work</a></p>',
     '<a href="/en/laser-medicine/how-lasers-work/">How lasers work</a> [[all_en]]</p>\n'
     f'<p>[[versions_pre]] <a href="{EN_URL}">[[versions_en]]</a> [[versions_mid]] <a href="{DE_URL}">[[versions_de]]</a>.</p>')

# 2) Video-Texte in Attributen (srcdoc / title)
rep1('<b>&#9654;</b>Play Short<small>The video is only loaded from YouTube (Google) when you click. Details in our privacy policy.</small>',
     '<b>&#9654;</b>[[short_play]]<small>[[short_note]]</small>')
rep1('title="The first laser treatment on a human – New York, 1961"', 'title="[[short_title]]"')

# 3) srcdoc maskieren
masks = []
def mask(m):
    masks.append(m.group(0))
    return f'@@MASK{len(masks)-1}@@'
work = re.sub(r'srcdoc="[^"]*"', mask, src)

# 4) Alle Textknoten -> Segmente
segs = {}
order = []
def sub(m):
    txt = m.group(1)
    if not re.search(r'[A-Za-z]', txt):
        return m.group(0)
    core = txt.strip()
    lead = txt[:len(txt) - len(txt.lstrip())]
    trail = txt[len(txt.rstrip()):]
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:;·]+)+', core):
        return m.group(0)
    # führende Platzhalter (z. B. [[in_en]]) samt Satzzeichen aus dem Segment herauslösen
    mm = re.match(r'((?:\[\[\w+\]\][\s.:;·,]*)+)', core)
    pre = ""
    if mm:
        pre = mm.group(1)
        core = core[len(pre):]
    key = f"s{len(order)+1}"
    order.append(key)
    segs[key] = core
    return ">" + lead + pre + f"[[{key}]]" + trail + "<"
tpl = re.sub(r'>([^<]+)<', sub, work)
for i, s in enumerate(masks):
    tpl = tpl.replace(f'@@MASK{i}@@', s)

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
open(f"{HERE}/en_src.html", "w", encoding="utf-8").write(src)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'srcdoc="[^"]*"', ' ', tpl)
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
