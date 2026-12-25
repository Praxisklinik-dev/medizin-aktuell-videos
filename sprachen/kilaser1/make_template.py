import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/lasers-ai-how-ai-could-change-laser-treatment/"
DE_URL = "https://medizin-aktuell.eu/laser-ki-kuenstliche-intelligenz-laserbehandlung/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# 1) Interne Links -> EN mit Hinweis "(auf Englisch)"
rep1('<a href="/en/laser-medicine/how-lasers-work/">How do medical lasers work?</a>.</p>',
     '<a href="/en/laser-medicine/how-lasers-work/">How do medical lasers work?</a> [[in_en]].</p>')
rep1('<a href="/en/ai-in-skin-cancer-detection-what-apps-and-devices-can-do/">AI in skin cancer detection</a>.</p>',
     '<a href="/en/ai-in-skin-cancer-detection-what-apps-and-devices-can-do/">AI in skin cancer detection</a> [[in_en]].</p>')
rep1('<a href="/en/laser-myths-3-laser-in-summer/">Laser myths checked (3): laser treatment in summer</a> explains why.</p>',
     '<a href="/en/laser-myths-3-laser-in-summer/">Laser myths checked (3): laser treatment in summer</a> [[in_en]] explains why.</p>')
rep1('<a href="/en/laser-medicine/laser-safety-who-may-treat/">Laser safety: who may treat?</a>.</li></ul>',
     '<a href="/en/laser-medicine/laser-safety-who-may-treat/">Laser safety: who may treat?</a> [[in_en]].</li></ul>')
rep1('<a href="/en/laser-medicine/treatment-companion/">treatment companion</a> offers guidance',
     '<a href="/en/laser-medicine/treatment-companion/">treatment companion</a> [[in_en]] offers guidance')
rep1('<a href="/en/tag/series-history-of-the-laser-en/">“History of the laser”</a>.</p>',
     '<a href="/en/tag/series-history-of-the-laser-en/">“History of the laser”</a> [[in_en]].</p>')
rep1('<a href="/en/laser-medicine/treatment-companion/">Treatment companion</a></p>',
     '<a href="/en/laser-medicine/treatment-companion/">Treatment companion</a> [[all_en]]</p>\n'
     f'<p>[[versions_pre]] <a href="{EN_URL}">[[versions_en]]</a> [[versions_mid]] <a href="{DE_URL}">[[versions_de]]</a>.</p>')
# Serie: Teil 2 und Teil 4 -> gleiche Sprache (Build setzt URL), Teil 3 -> EN
rep1('<a href="/en/ai-skin-diagnosis-before-laser-treatment/">', '<a href="[[url_p2]]">')
rep1('<a href="/en/ai-laser-medicine-ai-act-mdr-gdpr/">', '<a href="[[url_p4]]">')
rep1('Part 3: AI in laser eye surgery and stone lasers</a>', 'Part 3: AI in laser eye surgery and stone lasers</a> [[in_en]]')

# 2) Video-Texte in Attributen (srcdoc / title)
rep1('<b>&#9654;</b>Play Short<small>The video is only loaded from YouTube (Google) when you click. Details in our privacy policy.</small>',
     '<b>&#9654;</b>[[short_play]]<small>[[short_note]]</small>')
rep1('title="AI and lasers: what can it really do?"', 'title="[[short_title]]"')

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
