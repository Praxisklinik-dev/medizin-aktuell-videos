import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/n/neuropathy/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/n/neuropathie/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Neuropathy (Polyneuropathy): Symptoms, Causes and Treatment","inLanguage":"en"', '"name":"[[ld_name]]","inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalCondition","name":"Neuropathy","alternateName":["Polyneuropathy","Peripheral neuropathy"]}',
                  '"about":{"@type":"MedicalCondition","name":"[[ld_about]]","alternateName":["[[ld_alt1]]","[[ld_alt2]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Neuropathy"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 6, LD_T

rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/n/">N</a> › Neuropathy</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[term]]</p>')
# same-language targets: pregabalin + gabapentin (inline + pregabalin chip)
rep1('<a href="/en/medical-encyclopedia/p/pregabalin/">pregabalin</a>', '<a href="[[url_pregabalin]]">pregabalin</a>')
rep1('<a href="/en/medical-encyclopedia/g/gabapentin/">gabapentin</a>', '<a href="[[url_gabapentin]]">gabapentin</a>')
rep1('<li><a href="/en/medical-encyclopedia/p/pregabalin/">Pregabalin</a></li>', '<li><a href="[[url_pregabalin]]">Pregabalin</a></li>')
# related chips → EN with hint inside the chip
rel = re.search(r'<ul class="ma-term-rel">.*?</ul>', src, re.S).group(0)
chips = re.findall(r'<li><a href="/en/[^"]+">[^<]+</a></li>', rel)
assert len(chips) == 7, len(chips)
for old in chips:
    rep1(old, old.replace('</a></li>', ' [[in_en]]</a></li>'))
# EN + DE version chips
rep1('<li><a href="[[url_pregabalin]]">Pregabalin</a></li></ul>',
     f'<li><a href="[[url_pregabalin]]">Pregabalin</a></li><li><a href="{EN_URL}">[[version_en]]</a></li><li><a href="{DE_URL}">[[version_de]]</a></li></ul>')
# inline links → EN with hint
inl = re.findall(r'<a href="/en/[^"]+">[^<]+</a>', src)
inl = [a for a in dict.fromkeys(inl) if "[[in_en]]" not in a and "[[crumb]]" not in a]
assert len(inl) == 13, (len(inl), inl)
for old in inl:
    assert src.count(old) == 1, old
    src = src.replace(old, old.replace('</a>', '</a> [[in_en]]', 1))
rep1('from beginner to exam level.</p><a class="ma-btn" href="/en/medical-quiz/">',
     'from beginner to exam level [[in_en]].</p><a class="ma-btn" href="/en/medical-quiz/">')
rep1('Where tingling hands come from</a></p>', 'Where tingling hands come from</a> [[in_en]]</p>')
assert src.count("[[in_en]]") == 7 + 13 + 2, src.count("[[in_en]]")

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
    parts = re.split(r'(\s*\[\[\w+\]\][.:;,]*\s*)', core)
    outp = ""
    for i, part in enumerate(parts):
        if i % 2 == 1:
            outp += part; continue
        key = f"s{len(order)+1}"
        order.append(key)
        segs[key] = part
        outp += f"[[{key}]]"
    return ">" + lead + pre + outp + post + trail + "<"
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
