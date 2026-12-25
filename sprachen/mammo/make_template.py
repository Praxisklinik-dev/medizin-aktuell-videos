import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/ai-in-mammography-screening-what-the-large-studies-show/"
DE_URL = "https://medizin-aktuell.eu/ki-mammographie-screening/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

def repn(old, new, n):
    global src
    assert src.count(old) == n, (src.count(old), old[:80])
    src = src.replace(old, new)

# 1) Interne Links -> EN mit Hinweis
rep1('<a href="/en/medical-encyclopedia/b/breast-cancer/">breast cancer</a>.</p>',
     '<a href="/en/medical-encyclopedia/b/breast-cancer/">breast cancer</a> [[in_en]].</p>')
rep1('<p>More on this topic: <a href="/en/ai-in-medicine-2026-where-it-really-helps-today-and-where-it-doesnt/">AI in Medicine 2026 – an overview</a>.</p>',
     '<p>More on this topic: <a href="/en/ai-in-medicine-2026-where-it-really-helps-today-and-where-it-doesnt/">AI in Medicine 2026 – an overview</a> [[in_en]].</p>\n'
     f'<p>[[versions_pre]] <a href="{EN_URL}">[[versions_en]]</a> [[versions_mid]] <a href="{DE_URL}">[[versions_de]]</a>.</p>')

# 2) Video-Texte in Attributen (srcdoc / title)
rep1('<b>&#9654;</b>Play Short<small>The video is only loaded from YouTube (Google) when you click. Details in our privacy policy.</small>',
     '<b>&#9654;</b>[[short_play]]<small>[[short_note]]</small>')
rep1('<b>&#9654;</b>Play short<small>The video is only loaded from YouTube (Google) when you click. Details in the privacy policy.</small>',
     '<b>&#9654;</b>[[short_play]]<small>[[short_note]]</small>')
rep1('title="Does AI find breast cancer earlier? – Medizin Aktuell"', 'title="[[short_title]] – Medizin Aktuell"')
rep1('title="Does AI find breast cancer earlier?"', 'title="[[short_title]]"')

# 3) srcdoc-Attribute maskieren, damit der Segmentierer sie nicht anfasst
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
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:·]+)+', core):
        return m.group(0)
    key = f"s{len(order)+1}"
    order.append(key)
    segs[key] = core
    return ">" + lead + f"[[{key}]]" + trail + "<"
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
