import re, json
HERE = __file__.rsplit('/', 1)[0]
src = open(f"{HERE}/en_src.html", encoding="utf-8").read()

EN_URL = "https://medizin-aktuell.eu/en/tailor-made-gene-scissors-how-baby-kj-is-changing-the-approval-of-rare-disease-therapies/"
DE_URL = "https://medizin-aktuell.eu/personalisierte-crispr-therapie-baby-kj-fda/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# same-language target: gene therapy overview (exists in all 8 languages); add EN/DE version links
rep1('<a href="/en/gene-therapy-gene-editing-overview/">Gene therapy and gene editing – an overview</a></p>',
     f'<a href="[[url_overview]]">[[overview_title]]</a> · <a href="{EN_URL}">[[version_en]]</a> · <a href="{DE_URL}">[[version_de]]</a></p>')
# EN-only links → hint
for s in ['urea cycle disorders</a>', 'base editing</a>', 'CRISPR-Cas9 or base editing?</a>']:
    rep1(s, s + ' [[in_en]]')
assert src.count("[[in_en]]") == 3
# mixed-markup sentences → one key each (translators may use <strong>/<em> inside these only)
H = {
 "h1": 'Within <strong>around six months</strong>, a team in Philadelphia developed a CRISPR therapy tailored to KJ\'s individual mutation, which was delivered directly to the liver in lipid nanoparticles.',
 "h2": 'The case was published in the <em>New England Journal of Medicine</em> in May 2025.',
 "h3": 'In 2026, it presented a customisable prime editing platform in the <em>American Journal of Human Genetics</em> that targets disease-causing variants in seven genes responsible for urea cycle disorders.',
 "h4": 'In a two-part analysis in <em>Health Affairs</em> (June 2026), researchers point out that approval under the draft would probably rest on a single pivotal trial plus confirmatory evidence.',
}
for k, v in H.items():
    rep1(v, f"[[{k}]]")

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

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
segs.update(H); order += list(H)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<[^>]+>', ' ', tpl)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
