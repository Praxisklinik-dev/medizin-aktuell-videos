import re, json, hashlib, sys, html
from pathlib import Path

here = Path(__file__).parent
en = (here / "en.html").read_text()
css = en.split("<div class=\"ma-term\">")[0]  # "<!-- wp:html -->\n<style ...>...</style>\n"

meta = {
    "tr": {"name": "Testis Torsiyonu: Belirtiler, Acil Durum ve Tedavi", "term": "Testis torsiyonu", "alt": ["Testis dönmesi", "Spermatik kord torsiyonu"]},
    "es": {"name": "Torsión testicular: signos, urgencia y tratamiento", "term": "Torsión testicular", "alt": ["Testículo torsionado", "Torsión del cordón espermático"]},
    "fr": {"name": "Torsion testiculaire : signes, urgence et traitement", "term": "Torsion testiculaire", "alt": ["Torsion du testicule", "Torsion du cordon spermatique"]},
    "it": {"name": "Torsione testicolare: segni, emergenza e trattamento", "term": "Torsione testicolare", "alt": ["Testicolo torto", "Torsione del funicolo spermatico"]},
    "fi": {"name": "Kiveksen kiertymä: oireet, hätätilanne ja hoito", "term": "Kiveksen kiertymä", "alt": ["Kivestorsio", "Siemennuoran kiertymä"]},
    "da": {"name": "Testikeltorsion: tegn, akut tilstand og behandling", "term": "Testikeltorsion", "alt": ["Drejet testikel", "Torsion af sædstrengen"]},
    "nb": {"name": "Testikkeltorsjon: tegn, akutt tilstand og behandling", "term": "Testikkeltorsjon", "alt": ["Vridd testikkel", "Torsjon av sædstrengen"]},
    "sv": {"name": "Testikelvridning: tecken, akut tillstånd och behandling", "term": "Testikelvridning", "alt": ["Testikeltorsion", "Vriden sädessträng"]},
}

def build(lang):
    body = (here / f"{lang}.body.html").read_text().strip()
    m = meta[lang]
    ld = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": m["name"], "inLanguage": lang,
          "isPartOf": {"@type": "WebSite", "name": "Medizin Aktuell", "url": "https://medizin-aktuell.eu/"},
          "about": {"@type": "MedicalCondition", "name": m["term"], "alternateName": m["alt"]},
          "mainEntity": {"@type": "DefinedTerm", "name": m["term"], "inDefinedTermSet": "https://medizin-aktuell.eu/en/medical-encyclopedia/"},
          "lastReviewed": "2026-12-19"}
    out = css + body + "\n<script type=\"application/ld+json\">" + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>\n<!-- /wp:html -->"
    (here / f"{lang}.html").write_text(out)
    return out

def stats(t):
    b = t.split("</style>")[1]
    b = re.sub(r"<script.*?</script>", "", b, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", b)
    tags = re.findall(r"<(/?[a-z0-9]+)", b)
    return {
        "h2": b.count("<h2>"), "details": b.count("<details>"), "tr": b.count("<tr>"), "li": b.count("<li>"),
        "links": len(re.findall(r'href="', b)), "ext": sorted(set(re.findall(r'href="(https?://[^"]+)"', b))),
        "warn": b.count("ma-warn"), "faq": b.count("ma-faq"), "cta": b.count("ma-term-cta"), "src": b.count("ma-term-src"),
        "note": b.count("ma-term-note"), "kurz": b.count("ma-term-kurz"), "rel": b.count("ma-term-rel"), "crumb": b.count("ma-term-crumb"),
        "meta": b.count("ma-term-meta"), "table": b.count("<table>"), "figcaption": b.count("<figcaption>"),
        "backslash": "\\" in t, "script_count": t.count("<script"), "tags": len(tags),
        "nums": sorted(set(re.findall(r"\d[\d.,–-]*", txt))),
    }

def wellformed(t):
    from html.parser import HTMLParser
    class P(HTMLParser):
        def __init__(s): super().__init__(); s.stack=[]; s.err=[]
        def handle_starttag(s, tag, a):
            if tag not in ("br","img","hr","meta","link","input"): s.stack.append(tag)
        def handle_endtag(s, tag):
            if s.stack and s.stack[-1]==tag: s.stack.pop()
            else: s.err.append((tag, list(s.stack[-3:])))
    p=P(); p.feed(t.split("</style>")[1]); return p.err, p.stack

if __name__ == "__main__":
    ref = stats(en)
    for lang in sys.argv[1:]:
        out = build(lang)
        s = stats(out)
        err, stack = wellformed(out)
        diffs = {k: (ref[k], s[k]) for k in ref if k != "nums" and ref[k] != s[k]}
        numdiff = (sorted(set(ref["nums"]) - set(s["nums"])), sorted(set(s["nums"]) - set(ref["nums"])))
        sha = hashlib.sha256(out.encode()).hexdigest()
        print(lang, "bytes", len(out.encode()), "sha256:" + sha, "DIFFS:", diffs, "NUMDIFF:", numdiff, "ERR:", err, stack)
