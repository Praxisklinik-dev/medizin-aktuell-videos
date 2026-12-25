import re
HERE = __file__.rsplit('/', 1)[0]
en = open(f"{HERE}/en.html", encoding="utf-8").read()
out = en

def rep(old, key, count=1):
    global out
    n = out.count(old)
    assert n == count, (key, n, old[:70])
    out = out.replace(old, f"[[{key}]]")

def para(start, key):
    m = re.search(r'<p>(' + re.escape(start) + r'.*?)</p>', out)
    assert m, key
    rep(m.group(1), key)

# lead
rep(re.search(r'<p><strong>(On the day after Thanksgiving.*?)</strong></p>', out).group(1), "lead")
# glance
rep("At a glance", "glance_h")
gl = re.search(r'<aside class="ma-laser-glance">.*?<ul>(.*?)</ul></aside>', out).group(1)
items = re.findall(r'<li>(.*?)</li>', gl)
assert len(items) == 5
for i, it in enumerate(items, 1):
    rep(it, f"g{i}")

rep("Thanksgiving 1981: A turkey in the lab", "h2_1")
para("At IBM's Thomas J. Watson Research Center", "p1a")
para("For comparison, Wynne irradiated", "p1b")
rep("Did you know?", "dyk_b", 3)
rep(" The three IBM researchers were honoured for their discovery. In 2011 Srinivasan received the National Medal of Technology and Innovation, the highest US award for technological innovation. IBM had filed the patent application in December 1982.", " [[dyk1]]")
out = out.replace("[[ [[dyk1]]]]", " [[dyk1]]")

rep("1983: From cartilage to cornea", "h2_2")
para("On 20 May 1983 Srinivasan presented", "p2a")
para("The idea behind it: the cornea", "p2b")

rep("PRK: The first laser eye treatment in humans", "h2_3")
para("Removing tissue from the corneal surface", "p3a")
para("One drawback of PRK", "p3b")

rep("LASIK: Laser under the flap", "h2_4")
para("The solution came from an older idea", "p4a")
para("In LASIK a thin corneal flap", "p4b")

rep("Femtosecond: An accident with consequences", "h2_5")
para("At first the flap was cut with a fine blade", "p5a")
para("Kurtz recognised the potential", "p5b")
rep(" The technique that makes such ultrashort yet powerful pulses possible is called chirped pulse amplification. Gérard Mourou and Donna Strickland developed it in the 1980s. In 2018 both received the Nobel Prize in Physics for it, together with Arthur Ashkin, who was honoured for optical tweezers.", " [[dyk2]]")
out = out.replace("[[ [[dyk2]]]]", " [[dyk2]]")

rep("SMILE: no flap, through a small incision", "h2_6")
para("The next step did away with the flap", "p6a")
rep(" One of the first larger studies came from Germany. In 2011 ophthalmologists led by Walter Sekundo from Marburg and Erfurt published six-month results for 91 eyes in the British Journal of Ophthalmology. In the USA, approval for short-sightedness followed in September 2016.", " [[dyk3]]")
out = out.replace("[[ [[dyk3]]]]", " [[dyk3]]")
old = '<p>Today PRK and related surface procedures, LASIK with a femtosecond laser and SMILE exist side by side. Each procedure has its own requirements and risks, such as dry eyes or sensitivity to glare. Whether laser eye surgery is an option at all can be determined by a thorough examination by an ophthalmologist. An overview of today\'s procedures is given on our page <a href="/en/laser-medicine/laser-eye-surgery/">Laser eye surgery</a>.</p>'
assert out.count(old) == 1
out = out.replace(old, '<p>[[p6c_pre]] <a href="/en/laser-medicine/laser-eye-surgery/">[[link_les]]</a> [[in_en]].</p>')

rep("What surveys after LASIK show", "h2_7")
para("How do people really fare after laser eye surgery", "p7a")
para("More than 95 per cent of participants", "p7b")
para("The studies have limits", "p7c")

rep("What does this mean for patients?", "h2_8")
old = '<li>Have a thorough eye examination beforehand. A thin or cone-shaped cornea, for example in <a href="/en/medical-encyclopedia/k/keratoconus/">keratoconus</a>, can rule out certain procedures.</li>'
assert out.count(old) == 1
out = out.replace(old, '<li>[[l8a_pre]] <a href="/en/medical-encyclopedia/k/keratoconus/">[[link_keratoconus]]</a> [[in_en]] [[l8a_post]]</li>')
rep("Mention any existing dry eyes and your visual needs at night, for example for driving.", "l8b")
rep("Ask which procedure is suitable for you and why, and have the possible side effects explained.", "l8c")
rep("In Germany, laser eye surgery to correct a refractive error is generally not covered by statutory health insurance; other countries have their own rules.", "l8d")

rep("Frequently asked questions", "faq_h")
faq = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', out)
assert len(faq) == 5
for i, (q, a) in enumerate(faq, 1):
    rep(q, f"q{i}")
    rep(a, f"a{i}")

old = '<p><strong>Series "History of the laser":</strong> <a href="/en/history-of-the-laser-3-selective-photothermolysis/">Back to Part 3: The breakthrough – selective photothermolysis</a> · Part 4: Laser eye surgery – from a turkey to SMILE (this article) · <a href="/en/history-of-the-laser-5-fractional-lasers-today/">Continue to Part 5: Fractional lasers and the present day</a></p>'
assert out.count(old) == 1
out = out.replace(old, '<p><strong>[[series_h]]</strong> <a href="/en/history-of-the-laser-3-selective-photothermolysis/">[[s3]]</a> · [[s4]] · <a href="/en/history-of-the-laser-5-fractional-lasers-today/">[[s5]]</a> [[series_post]]</p>')

old = '<p><strong>Read more:</strong> <a href="/en/laser-medicine/">Laser medicine overview</a> · <a href="/en/laser-medicine/laser-eye-surgery/">Laser eye surgery</a> · <a href="/en/laser-medicine/how-lasers-work/">How lasers work</a> · <a href="/en/laser-medicine/treatment-companion/">Treatment companion</a></p>'
assert out.count(old) == 1
out = out.replace(old, '<p><strong>[[read_h]]</strong> <a href="/en/laser-medicine/">[[r1]]</a> · <a href="/en/laser-medicine/laser-eye-surgery/">[[r2]]</a> · <a href="/en/laser-medicine/how-lasers-work/">[[r3]]</a> · <a href="/en/laser-medicine/treatment-companion/">[[r4]]</a> [[read_post]]</p>\n<p>[[versions_pre]] <a href="https://medizin-aktuell.eu/en/history-of-the-laser-4-laser-eye-surgery/">[[versions_en]]</a> [[versions_mid]] <a href="https://medizin-aktuell.eu/geschichte-des-lasers-4-augenlaser/">[[versions_de]]</a>.</p>')

rep("General information, not a substitute for medical advice. Last updated: December 2026.", "disclaimer")
rep("Play Short", "short_play")
rep("The video is only loaded from YouTube (Google) when you click. Details in our privacy policy.", "short_note")
out = out.replace('title="Laser eye surgery began with a turkey"', 'title="[[short_title]]"')
rep("The key points in under a minute – our YouTube Short (in German; English transcript in the video description; AI-generated voice-over).", "short_caption")

rep("<h3>Sources</h3>", "<h3>[[sources_h]]</h3>")
out = out.replace("[[<h3>[[sources_h]]</h3>]]", "<h3>[[sources_h]]</h3>")
srcs = re.findall(r'rel="noopener">(.*?)</a></li>', out)
assert len(srcs) == 12, len(srcs)
for i, s in enumerate(srcs, 1):
    rep(s, f"src{i}")

open(f"{HERE}/template.html", "w", encoding="utf-8").write(out)
keys = re.findall(r'\[\[(\w+)\]\]', out)
print(len(set(keys)), sorted(set(keys), key=keys.index))
txt = re.sub(r'<[^>]+>', ' ', re.sub(r'srcdoc="[^"]*"', '', out))
txt = re.sub(r'\[\[\w+\]\]', ' ', txt)
print("LEFTOVER:", re.findall(r'[A-Za-z]{4,}', txt))
