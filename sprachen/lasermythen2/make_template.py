import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/laser-myths-2-laser-cancer-radiation/"
DE_URL = "https://medizin-aktuell.eu/laser-mythen-2-laser-krebs-strahlung/"
BASE = "https://medizin-aktuell.eu"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# Laser-Mythen 1: Beitrag derselben Sprache (Platzhalter, in build.py je Sprache ersetzt), kein Hinweis
rep1('<a href="/en/laser-myths-1-hair-removal-permanent/">Back to Part 1: "Laser hair removal is forever"</a>',
     '<a href="@@LM1@@">Back to Part 1: "Laser hair removal is forever"</a>')
# Listenzeilen: ein Hinweis je Liste, danach Fassungen-Satz
rep1('<p><strong>More laser series:</strong> <a href="/en/tag/series-history-of-the-laser-en/">History of the laser</a> · <a href="/en/tag/series-lasers-and-ai-en/">Lasers &amp; AI</a></p>',
     '<p><strong>More laser series:</strong> <a href="@@/en/tag/series-history-of-the-laser-en/">History of the laser</a> · <a href="@@/en/tag/series-lasers-and-ai-en/">Lasers &amp; AI</a> [[all_en]]</p>')
rep1('<p><strong>Read more:</strong> <a href="/en/laser-medicine/">Laser medicine overview</a> · <a href="/en/laser-medicine/how-lasers-work/">How lasers work</a> · <a href="/en/laser-medicine/laser-eye-surgery/">Laser eye surgery</a> · <a href="/en/laser-medicine/vascular-laser/">Vascular laser</a></p>',
     '<p><strong>Read more:</strong> <a href="@@/en/laser-medicine/">Laser medicine overview</a> · <a href="@@/en/laser-medicine/how-lasers-work/">How lasers work</a> · <a href="@@/en/laser-medicine/laser-eye-surgery/">Laser eye surgery</a> · <a href="@@/en/laser-medicine/vascular-laser/">Vascular laser</a> [[all_en]]</p>\n'
     f'<p>[[versions_pre]] <a href="{EN_URL}">[[versions_en]]</a> [[versions_mid]] <a href="{DE_URL}">[[versions_de]]</a>.</p>')
def inl(m):
    return f'<a href="@@{m.group(1)}">{m.group(2)}</a> [[in_en]]'
src = re.sub(r'<a href="(/en/[^"]+)">([^<]+)</a>', inl, src)
src = src.replace('href="@@/', f'href="{BASE}/')
assert 'href="/' not in src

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
    post = ""
    mm2 = re.search(r'((?:[\s.:;·,]*\[\[\w+\]\])+[\s.:;·,]*)$', core)
    if mm2:
        post = mm2.group(1); core = core[:len(core) - len(post)]
    key = f"s{len(order)+1}"
    order.append(key); segs[key] = core
    return ">" + lead + pre + f"[[{key}]]" + post + trail + "<"
tpl = re.sub(r'>([^<]+)<', sub, src)
open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
open(f"{HERE}/en_src.html", "w", encoding="utf-8").write(src)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order: f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<!--.*?-->', ' ', tpl, flags=re.S); txt = re.sub(r'<[^>]+>', ' ', txt); txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
