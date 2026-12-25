import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/history-of-the-laser-3-selective-photothermolysis/"
DE_URL = "https://medizin-aktuell.eu/geschichte-des-lasers-3-selektive-photothermolyse/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# 1) Interne Links -> EN mit Hinweis "(auf Englisch)"; Serienteile 2/4 -> Beitrag derselben Sprache
rep1('<a href="/en/laser-medicine/vascular-laser/">Vascular laser</a>.</p>',
     '<a href="/en/laser-medicine/vascular-laser/">Vascular laser</a> [[in_en]].</p>')
rep1('Laser safety: who may treat?</a>.', 'Laser safety: who may treat?</a> [[in_en]].')
rep1('Treatment companion</a>.</p>', 'Treatment companion</a> [[in_en]].</p>')
rep1('Skin care before and after laser treatment</a>.</li>', 'Skin care before and after laser treatment</a> [[in_en]].</li>')
rep1('href="/en/history-of-the-laser-2-first-medical-lasers/"', 'href="[[url_p2]]"')
rep1('href="/en/history-of-the-laser-4-laser-eye-surgery/"', 'href="[[url_p4]]"')
rep1('<a href="/en/laser-medicine/laser-scar-treatment/">Laser scar treatment</a></p>',
     '<a href="/en/laser-medicine/laser-scar-treatment/">Laser scar treatment</a> [[all_en]]</p>\n'
     f'<p>[[versions_pre]] <a href="{EN_URL}">[[versions_en]]</a> [[versions_mid]] <a href="{DE_URL}">[[versions_de]]</a>.</p>')

# 2) Video-Texte in Attributen (srcdoc / title)
rep1('<b>&#9654;</b>Play Short<small>The video is only loaded from YouTube (Google) when you click. Details in our privacy policy.</small>',
     '<b>&#9654;</b>[[short_play]]<small>[[short_note]]</small>')
rep1('title="Why lasers hit only the target – selective photothermolysis"', 'title="[[short_title]]"')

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
    mm = re.match(r'((?:\[\[\w+\]\][\s.:;·,]*)+)', core)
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
