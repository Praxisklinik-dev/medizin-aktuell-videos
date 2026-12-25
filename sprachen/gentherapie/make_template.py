import re, json
HERE = __file__.rsplit('/', 1)[0]
en = open(f"{HERE}/en.html", encoding="utf-8").read()
src = en

EN_URL = "https://medizin-aktuell.eu/en/gene-therapy-gene-editing-overview/"
DE_URL = "https://medizin-aktuell.eu/gentherapie-gen-editing-ueberblick/"

def rep1(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old[:80])
    src = src.replace(old, new)

# 1) UK-spezifische FAQ -> EU-neutral (wie DE)
rep1("<summary>Which gene therapies are approved in the UK and EU?</summary>",
     "<summary>Which gene therapies are approved in the EU?</summary>")
rep1(" The UK approves medicines separately through the MHRA; whether and where they are given is decided by specialist centres.",
     " Whether and where they are given is decided by the specialist centres.")

# 2) Sprachfassungen-Absatz
rep1('<p>German version: <a href="/gentherapie-gen-editing-ueberblick/">Gentherapie und Gen-Editing 2026: Der Überblick</a> · See also: <a href="/en/longevity-overview/">Longevity in 2026: what research really shows</a></p>',
     f'<p>[[versions_pre]] <a href="{EN_URL}">[[versions_en]]</a> [[versions_mid]] <a href="{DE_URL}">[[versions_de]]</a>. [[see_also]] <a href="/en/longevity-overview/">[[longevity]]</a> [[in_en]].</p>')

# 3) Hinweise "auf Englisch"
# Absätze mit Episoden-Links: ein Hinweis je Absatz
rep1('<a href="/en/future-of-medicine-episode-2-week-47-2026/">Episode 2</a>.</p>',
     '<a href="/en/future-of-medicine-episode-2-week-47-2026/">Episode 2</a> [[all_en]].</p>')
rep1('Episode 6 (gene editing for sickle cell disease)</a>.</p>',
     'Episode 6 (gene editing for sickle cell disease)</a> [[all_en]].</p>')
# Vergleichsseiten: Hinweis im Einleitungssatz
rep1('<p>Our short comparison pages answer common specific questions:</p>',
     '<p>[[cmp_intro]] [[all_en]]:</p>')
# Lexikon-Begriffe
rep1('<a href="/en/medical-encyclopedia/t/thalassaemia/">Thalassaemia</a></p>',
     '<a href="/en/medical-encyclopedia/t/thalassaemia/">Thalassaemia</a> [[all_en]]</p>')
# Einzel-Links in Absätzen / Listen: Hinweis nach jedem Link
single = [
 'More about CRISPR/Cas9</a>.',
 'Base, prime and epigenetic editing reach the clinic</a>.',
 'Casgevy at the Charité: first patient treated outside a trial</a></li>',
 'Casgevy: approval also for children aged two and over</a></li>',
 'Lonvo-z – in-body gene editing nears US approval</a></li>',
 'CTX310 still works after one year</a></li>',
 'How Baby KJ is changing the approval of rare disease therapies</a></li>',
 'Klotho as an mRNA therapy</a></li>',
 'Why experts warn against them</a>.',
 'mRNA vaccine or gene therapy?</a>.</p></details>',
 'Gene therapy or cell therapy? The differences compared</a></p>',
]
for s in single:
    rep1(s, s.replace('</a>', '</a> [[in_en]]', 1))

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
    # Platzhalter-Teile nicht übersetzen lassen
    if re.fullmatch(r'(\[\[\w+\]\]|[\s.:·]+)+', core):
        return m.group(0)
    key = f"s{len(order)+1}"
    order.append(key)
    segs[key] = core
    return ">" + lead + f"[[{key}]]" + trail + "<"
tpl = re.sub(r'>([^<]+)<', sub, src)

open(f"{HERE}/template.html", "w", encoding="utf-8").write(tpl)
open(f"{HERE}/en_src.html", "w", encoding="utf-8").write(src)
json.dump(segs, open(f"{HERE}/segments.json", "w"), ensure_ascii=False, indent=1)
with open(f"{HERE}/segments.txt", "w", encoding="utf-8") as f:
    for k in order:
        f.write(f"{k}\t{segs[k]}\n")
print(len(order), "segments")
txt = re.sub(r'<[^>]+>', ' ', tpl)
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{3,}', txt))
