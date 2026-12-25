import re, sys
HERE = __file__.rsplit('/', 1)[0]
en = open(f"{HERE}/en.html", encoding="utf-8").read()
out = en

def rep(old, key, count=1):
    global out
    n = out.count(old)
    assert n == count, (key, n, old[:60])
    out = out.replace(old, f"[[{key}]]")

# lead
m = re.search(r'<p><strong>(On 27 July 2026.*?)</strong></p>', out); rep(m.group(1), "lead")
rep("At a glance", "glance_h")
gl = re.search(r'<aside class="ma-laser-glance">.*?<ul>(.*?)</ul></aside>', out).group(1)
for i, li in enumerate(re.findall(r'<li>(.*?)</li>', gl), 1):
    rep(li, f"g{i}")
rep(re.search(r'<p>(This is the fourth.*?)</p>', out).group(1), "intro")
rep("The AI Act: what applies when?", "h2_1")
rep(re.search(r'<p>(Regulation \(EU\) 2024/1689, known.*?)</p>', out).group(1), "p1a")
rep(re.search(r'<p>(With Regulation \(EU\) 2026/1744.*?)</p>', out).group(1), "p1b")
rep("Stand-alone high-risk AI", "l1a_b")
rep(" under Annex III, for example in education or recruitment: obligations from 2 December 2027 instead of 2 August 2026.", "l1a")
rep("AI in regulated products", "l1b_b")
rep(" under Annex I, including medical devices: obligations from 2 August 2028 instead of 2 August 2027.", "l1b")
rep(re.search(r'<p>(The AI literacy obligation.*?)</p>', out).group(1), "p1c")
rep("When is AI in a laser “high-risk”?", "h3_1")
rep(re.search(r'<p>(Under Article 6 of the AI Act.*?)</p>', out).group(1), "p1d")
rep(re.search(r'<p>(For high-risk AI, the regulation.*?)</p>', out).group(1), "p1e")
rep("What is still open", "h3_2")
rep(re.search(r'<p>(In December 2025, the European Commission.*?)</p>', out).group(1), "p1f")
rep(re.search(r'<p>(In Germany, the AI Market Surveillance.*?)</p>', out).group(1), "p1g")
rep("Medical Device Regulation: the rules already in force", "h2_2")
rep(re.search(r'<p>(Software is a medical device if.*?)</p>', out).group(1), "p2a")
rep(re.search(r'<p>(If there are problems with a medical device.*?)</p>', out).group(1), "p2b")
rep("NiSV: the physician-only rule remains", "h2_3")
rep(re.search(r'<p>(In Germany, the Ordinance on Protection.*?) <a href="/en/laser-medicine/laser-safety-who-may-treat/">Laser safety: who may treat\?</a>\.</p>', out).group(1), "p3_pre")
out = out.replace('[[p3_pre]] <a href="/en/laser-medicine/laser-safety-who-may-treat/">Laser safety: who may treat?</a>.</p>',
                  '[[p3_pre]] <a href="/en/laser-medicine/laser-safety-who-may-treat/">[[link_safety]]</a> [[p3_post]]</p>')
rep("Liability: who is responsible for an AI error?", "h2_4")
rep(re.search(r'<p>(In its 2025 statement.*?)</p>', out).group(1), "p4a")
rep(re.search(r'<p>(For manufacturers, the situation.*?)</p>', out).group(1), "p4b")
rep("Data protection: your skin photos are health data", "h2_5")
rep(re.search(r'<p>(Photos of skin, scars or moles.*?)</p>', out).group(1), "p5a")
rep(re.search(r'<p>(You have the right to know.*?)</p>', out).group(1), "p5b")
rep("What does this mean for patients?", "h2_6")
rep(re.search(r'<p>(In the treatment room.*?see our article) <a', out).group(1), "p6_pre")
out = out.replace('[[p6_pre]] <a href="/en/the-ai-act-and-medicine-which-rules-apply-to-ai-in-healthcare/">The AI Act and medicine</a>.</p>',
                  '[[p6_pre]] <a href="/en/the-ai-act-and-medicine-which-rules-apply-to-ai-in-healthcare/">[[link_aiact]]</a> [[p6_post]]</p>')
assert "[[p6_post]]" in out
ul6 = re.search(r'<ul><li>(Ask specific questions.*?)</li><li>(If you feel.*?)</li><li>(If you suspect a treatment error.*?)</li></ul>', out)
rep(ul6.group(1), "l6a"); rep(ul6.group(2), "l6b"); rep(ul6.group(3), "l6c")
rep("Limits of the rules", "h2_7")
rep(re.search(r'<p>(Even good rules have gaps.*?)</p>', out).group(1), "p7")
rep("Five questions you can ask", "h2_8")
ul8 = re.search(r'<ul><li>(Is AI used.*?)</li><li>(Is the software CE-marked.*?)</li><li>(Who checks.*?)</li><li>(Where do my photos.*?)</li><li>(Can I object.*?)</li></ul>', out)
for i in range(1, 6): rep(ul8.group(i), f"q5_{i}")
old = '<p>You will find further questions for the preliminary consultation in our <a href="/en/laser-medicine/treatment-companion/">treatment companion</a>. How the rules for lasers have developed since the early days is shown in our series <a href="/en/tag/series-history-of-the-laser-en/">“History of the laser”</a>.</p>'
assert out.count(old) == 1
out = out.replace(old, '<p>[[p8_pre]] <a href="/en/laser-medicine/treatment-companion/">[[link_companion]]</a> [[p8_mid]] <a href="/en/tag/series-history-of-the-laser-en/">[[link_history]]</a> [[p8_post]]</p>')
rep("Frequently asked questions", "faq_h")
faq = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', out)
assert len(faq) == 5
for i, (q, a) in enumerate(faq, 1):
    rep(q, f"q{i}"); rep(a, f"a{i}")
old = '<p><strong>Read more:</strong> <a href="/en/laser-medicine/">Laser medicine overview</a> · <a href="/en/laser-medicine/laser-safety-who-may-treat/">Laser safety: who may treat?</a> · <a href="/en/laser-medicine/treatment-companion/">Treatment companion</a> · <a href="/en/laser-medicine/how-lasers-work/">How lasers work</a></p>'
assert out.count(old) == 1
out = out.replace(old, '<p><strong>[[read_h]]</strong> <a href="/en/laser-medicine/">[[r1]]</a> · <a href="/en/laser-medicine/laser-safety-who-may-treat/">[[r2]]</a> · <a href="/en/laser-medicine/treatment-companion/">[[r3]]</a> · <a href="/en/laser-medicine/how-lasers-work/">[[r4]]</a> [[read_post]]</p>')
old = '<p><strong>Series “Lasers &amp; AI”:</strong> <a href="/en/ai-laser-eye-surgery-stone-lasers/">Part 3: Precision by algorithm – AI in eye and stone lasers</a> · Part 4 (this article, end of the series) · <a href="/en/lasers-ai-how-ai-could-change-laser-treatment/">Back to the start: Part 1 – How AI could change laser treatment</a></p>'
assert out.count(old) == 1
out = out.replace(old, '<p><strong>[[series_h]]</strong> <a href="/en/ai-laser-eye-surgery-stone-lasers/">[[s3]]</a> · [[s4]] · <a href="/en/lasers-ai-how-ai-could-change-laser-treatment/">[[s1]]</a> [[series_post]]</p>\n<p>[[versions_pre]] <a href="https://medizin-aktuell.eu/en/ai-laser-medicine-ai-act-mdr-gdpr/">[[versions_en]]</a> [[versions_mid]] <a href="https://medizin-aktuell.eu/ki-laser-ki-verordnung-mdr-datenschutz/">[[versions_de]]</a>.</p>')
rep("General information, not a substitute for medical or legal advice. This article does not advertise any particular device, treatment or provider. Status: December 2026.", "disclaimer")
rep("Play short", "short_play")
rep("The video is only loaded from YouTube (Google) when you click. Details in the privacy policy.", "short_note")
rep("AI in laser medicine: which rules apply?", "short_title")
rep("The key points in one minute – our short on YouTube (Voice: AI replica of Dr. Görkem Atalay, authorised).", "short_caption")
rep("<h3>Sources</h3>", "<h3>[[sources_h]]</h3>".replace("[[", "").replace("]]", "")) if False else None
rep("Sources</h3>", "sources_h")
out = out.replace("[[sources_h]]", "[[sources_h]]</h3>")
srcs = re.findall(r'(<li><a href="[^"]+" target="_blank" rel="noopener">)(.*?)(</a></li>)', out)
assert len(srcs) == 17
for i, (a, t, b) in enumerate(srcs, 1):
    rep(t, f"src{i}")
rep("https://eur-lex.europa.eu/eli/reg/2024/1689/oj?locale=en", "url_eurlex")
left = re.findall(r'\[\[\w+\]\]', out)
open(f"{HERE}/template.html", "w", encoding="utf-8").write(out)
print(len(left), "placeholders")
print([k[2:-2] for k in left])
