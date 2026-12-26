import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/medical-encyclopedia/p/polysomnography/"
DE_URL = "https://medizin-aktuell.eu/medizin-lexikon/p/polysomnographie/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

m = re.search(r'<style id="ma-term-css">.*?</style>\n', src, re.S); STYLE = m.group(0); src = src.replace(STYLE, "[[STYLE]]\n")
m = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S); LD = m.group(0); src = src.replace(LD, "[[LD]]")
LD_T = LD.replace('"name":"Polysomnography (overnight sleep study)"', '"name":"[[ld_name]]"') \
         .replace('"inLanguage":"en"', '"inLanguage":"[[lang]]"') \
         .replace('"about":{"@type":"MedicalProcedure","name":"Polysomnography","alternateName":["PSG","Sleep study","Sleep laboratory test"]}', '"about":{"@type":"MedicalProcedure","name":"[[ld_about]]","alternateName":["PSG","[[ld_alt2]]","[[ld_alt3]]"]}') \
         .replace('"mainEntity":{"@type":"DefinedTerm","name":"Polysomnography"', '"mainEntity":{"@type":"DefinedTerm","name":"[[ld_about]]"')
assert LD_T.count("[[") == 6, LD_T

rep1('<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">Medical Encyclopedia</a> › <a href="/en/medical-encyclopedia/p/">P</a> › Polysomnography (overnight sleep study)</p>',
     '<p class="ma-term-crumb"><a href="/en/medical-encyclopedia/">[[crumb]]</a> › [[title]]</p>')
# RLS → page of the same language (inline + chip)
rep1('<a href="/en/medical-encyclopedia/r/restless-legs-syndrome/">Restless legs</a>', '<a href="[[url_rls]]">Restless legs</a>')
rep1('<li><a href="/en/medical-encyclopedia/r/restless-legs-syndrome/">Restless legs syndrome</a></li>', '<li><a href="[[url_rls]]">Restless legs syndrome</a></li>')
# related chips → EN with hint inside the chip
for old in ['<li><a href="/en/medical-encyclopedia/s/sleep-apnoea/">Sleep apnoea</a></li>',
            '<li><a href="/en/medical-encyclopedia/p/#polygraphy-home-sleep-apnoea-testing">Home respiratory polygraphy</a></li>',
            '<li><a href="/en/medical-encyclopedia/n/narcolepsy/">Narcolepsy</a></li>',
            '<li><a href="/en/medical-encyclopedia/m/#multiple-sleep-latency-test">Multiple sleep latency test</a></li>',
            '<li><a href="/en/medical-encyclopedia/r/#rem-sleep-behaviour-disorder">REM sleep behaviour disorder</a></li>',
            '<li><a href="/en/medical-encyclopedia/c/#cpap">CPAP</a></li>',
            '<li><a href="/en/medical-encyclopedia/s/#sleep-stages">Sleep stages</a></li>']:
    rep1(old, old.replace('</a></li>', ' [[in_en]]</a></li>'))
# EN + DE version chips
rep1('<li><a href="/en/medical-encyclopedia/s/#sleep-stages">Sleep stages [[in_en]]</a></li></ul>',
     f'<li><a href="/en/medical-encyclopedia/s/#sleep-stages">Sleep stages [[in_en]]</a></li><li><a href="{EN_URL}">[[version_en]]</a></li><li><a href="{DE_URL}">[[version_de]]</a></li></ul>')
# inline links → EN with hint
for old in ['<a href="/en/medical-encyclopedia/s/sleep-apnoea/">sleep apnoea</a>',
            '<a href="/en/medical-encyclopedia/e/electroencephalography-eeg/">EEG</a>',
            '<a href="/en/medical-encyclopedia/s/#sleep-stages">sleep stages</a>',
            '<a href="/en/medical-encyclopedia/p/#polygraphy-home-sleep-apnoea-testing">Home respiratory polygraphy</a>',
            '<a href="/en/medical-encyclopedia/c/#cpap">CPAP</a>',
            '<a href="/en/medical-encyclopedia/n/narcolepsy/">narcolepsy</a>',
            '<a href="/en/medical-encyclopedia/m/#multiple-sleep-latency-test">multiple sleep latency test</a>',
            '<a href="/en/medical-encyclopedia/s/sleepwalking/">sleepwalking</a>',
            '<a href="/en/medical-encyclopedia/r/#rem-sleep-behaviour-disorder">REM sleep behaviour disorder</a>',
            '<a href="/en/medical-encyclopedia/p/#periodic-limb-movements-in-sleep">periodic limb movements</a>',
            '<a href="/en/medical-encyclopedia/d/#daytime-sleepiness">daytime sleepiness</a>',
            '<a href="/en/medical-encyclopedia/s/#sleep-efficiency">sleep efficiency</a>',
            '<a href="/en/medical-encyclopedia/s/#sleep-diary">sleep diary</a>',
            '<a href="/en/medical-encyclopedia/m/#microsleep">microsleep</a>']:
    rep1(old, old.replace('</a>', '</a> [[in_en]]', 1))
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
