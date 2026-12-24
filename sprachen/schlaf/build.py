#!/usr/bin/env python3
# Build der Sprachfassungen für Mythos-Check Schlaf im Alter (EN 22843 / DE 22841)
import json, re, hashlib, html, sys, importlib
from pathlib import Path

HERE = Path(__file__).parent
EN = (HERE / 'en.html').read_text()

STEPS = {  # Mythos-Check 10.000 Schritte je Sprache (Protokoll)
    'tr': 'https://medizin-aktuell.eu/tr/gunde-10000-adim-gerekli-mi/',
    'es': 'https://medizin-aktuell.eu/es/10000-pasos-al-dia/',
    'fr': 'https://medizin-aktuell.eu/fr/10000-pas-par-jour/',
    'it': 'https://medizin-aktuell.eu/it/10000-passi-al-giorno/',
    'fi': 'https://medizin-aktuell.eu/fi/10000-askelta-paivassa/',
    'da': 'https://medizin-aktuell.eu/da/10000-skridt-om-dagen/',
    'nb': 'https://medizin-aktuell.eu/nb/10000-skritt-om-dagen/',
    'sv': 'https://medizin-aktuell.eu/sv/10000-steg-om-dagen/',
}
COFFEE_EN = 'https://medizin-aktuell.eu/en/myth-check-coffee-dehydrate/'
EN_URL = 'https://medizin-aktuell.eu/en/myth-check-older-people-less-sleep/'
DE_URL = 'https://medizin-aktuell.eu/mythos-check-schlaf-im-alter/'

SRC = [  # (url, title, note-key)
    ('https://pubmed.ncbi.nlm.nih.gov/29073412/', 'National Sleep Foundation’s sleep time duration recommendations: methodology and results summary', 'Sleep Health 2015;1(1):40–43'),
    ('https://www.thensf.org/wp-content/uploads/2022/12/NSF-2022-OlderAdults-Report-Digital.pdf', 'Promoting Healthy Sleep for Older Adults', 'n_report'),
    ('https://pmc.ncbi.nlm.nih.gov/articles/PMC2817908', 'Age-Related Reduction in Daytime Sleep Propensity and Nocturnal Slow Wave Sleep', 'Sleep 2010;33(2):211–223'),
    ('https://aasm.org/study-suggests-that-healthy-adults-may-need-less-sleep-as-they-age/', 'Study suggests that healthy adults may need less sleep as they age', 'n_press'),
    ('https://pubmed.ncbi.nlm.nih.gov/28384471/', 'Sleep and Human Aging', 'Neuron 2017;94(1):19–36'),
    ('https://www.eurekalert.org/news-releases/706478', 'No rest for the aged: As people get older, sleep quantity and quality decline', 'n_eurek'),
    ('https://www.barmer.de/presse/presseinformationen/newsletter-gesundheit-im-blick/brauchen-alte-menschen-wirklich-weniger-schlaf-1346390', 'Brauchen alte Menschen wirklich weniger Schlaf?', 'n_barmer1'),
    ('https://www.barmer.de/gesundheit-verstehen/leben/schlaf/schlaf-im-alter-1057106', 'Tipps für einen gesunden Schlaf im Alter', 'n_barmer2'),
    ('https://gesund.bund.de/schlafstoerungen', 'Schlafstörungen', 'n_bund'),
]
AUTH = ['Hirshkowitz M et al.: ', 'National Sleep Foundation: ', 'Dijk DJ, Groeger JA, Stanley N, Deacon S: ', 'American Academy of Sleep Medicine: ', 'Mander BA, Winer JR, Walker MP: ', 'EurekAlert/Cell Press: ', 'BARMER (Dr Ursula Marschall): ', 'BARMER: ', 'gesund.bund.de: ']

IFRAME_STYLE = "*{margin:0;padding:0;box-sizing:border-box}html,body{height:100%}a{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;padding:0 22px;background:#0B1629;color:#F3F5F9;font:600 17px/1.35 system-ui,-apple-system,Segoe UI,sans-serif;text-align:center;text-decoration:none}b{display:flex;align-items:center;justify-content:center;width:72px;height:72px;margin-bottom:16px;border-radius:50%;background:#C4302B;font-size:30px;color:#fff}small{display:block;margin-top:12px;font-weight:400;font-size:12px;color:#AEB9CB}"
YT = 'https://www.youtube-nocookie.com/embed/GN8_aikz9vQ?autoplay=1'


def build(lang, T):
    a = lambda k: T[k]
    extra112 = T.get('warn_113', '')
    out = []
    out.append(f'<p><strong>{a("intro")}</strong></p>')
    out.append(f'<div class="ma-verdict" data-v="teilweise"><span class="ma-verdict-label">{a("verdict_label")}</span><strong>{a("verdict")}</strong></div>')
    out.append(f'<p>{a("short")}</p>')
    out.append('<aside class="ma-kasten"><p><b>' + a('glance_h') + '</b></p><ul>' + ''.join(f'<li>{x}</li>' for x in T['glance']) + '</ul></aside>')
    out.append(f'<h2>{a("h2_origin")}</h2><p>{a("p_origin")}</p>')
    out.append(f'<h2>{a("h2_research")}</h2>')
    for k in ('p_rec', 'p_changes', 'p_opp', 'p_mean'):
        lead, body = T[k]
        out.append(f'<p><b>{lead}</b> {body}</p>')
    p_you = T['p_you'].replace('[COFFEE]', f'<a href="{COFFEE_EN}">{T["coffee_link"]}</a>').replace('[STEPS]', f'<a href="{STEPS[lang]}">{T["steps_link"]}</a>')
    p_you += ' ' + T['versions'].replace('[EN]', f'<a href="{EN_URL}">{T["en_name"]}</a>').replace('[DE]', f'<a href="{DE_URL}">{T["de_name"]}</a>')
    out.append(f'<h2>{a("h2_you")}</h2><p>{p_you}</p>')
    out.append('<aside class="ma-warn"><p class="ma-warn-h">' + a('warn_h') + '</p><ul>' + ''.join(f'<li>{x}</li>' for x in T['warn']) + f'</ul><p class="ma-warn-112">{a("warn_112")}{extra112}</p></aside>')
    out.append('<section class="ma-faq"><p class="ma-faq-h">' + a('faq_h') + '</p>' + ''.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q, ans in T['faq']) + '</section>')
    out.append(f'<p><em>{a("disclaimer")}</em></p>')
    for s in (T['play'], T['play_small'], T['title']):
        assert '"' not in s, 'Anführungszeichen in srcdoc/title'
    srcdoc = f'<style>{IFRAME_STYLE}</style><a href={YT}><b>&#9654;</b>{T["play"]}<small>{T["play_small"]}</small></a>'
    out.append(f'<figure class="ma-short" style="margin:2.2rem 0"><iframe src="{YT}" srcdoc="{srcdoc}" title="{T["title"]}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="display:block;width:100%;max-width:340px;aspect-ratio:9/16;border:0;border-radius:14px;margin:0 auto"></iframe><figcaption style="text-align:center">{a("figcaption")}</figcaption></figure>')
    lis = []
    for (url, title, note), auth in zip(SRC, AUTH):
        n = T[note] if note.startswith('n_') else note
        lis.append(f'<li>{auth}<a href="{url}">{title}</a>{n}</li>')
    out.append(f'<h3>{a("sources_h")}</h3><ul>' + ''.join(lis) + '</ul>')
    return ''.join(out)


def nums(s):
    return re.findall(r'\d+(?:[.,:\u202f\u00a0 ]\d+)*', re.sub(r'<[^>]+>', ' ', s))


def check(lang, h):
    errs = []
    if '\\' in h: errs.append('Backslash')
    if '<script' in h.lower(): errs.append('script')
    ce = re.findall(r'class="([^"]+)"', EN); ch = re.findall(r'class="([^"]+)"', h)
    if ce != ch: errs.append(f'classes {ch}')
    for tag in ('p', 'li', 'details', 'h2', 'h3', 'ul', 'aside', 'section', 'figure', 'iframe', 'a', 'b', 'strong', 'em'):
        ne, nh = len(re.findall(rf'<{tag}[ >]', EN)), len(re.findall(rf'<{tag}[ >]', h))
        if tag == 'a': ne += 2  # EN/DE-Fassung
        if ne != nh: errs.append(f'{tag}: EN {ne} / {lang} {nh}')
    # Wohlgeformtheit grob: Tag-Balance
    for tag in ('p', 'li', 'details', 'summary', 'ul', 'aside', 'section', 'figure', 'div', 'span', 'a', 'b', 'strong', 'em', 'h2', 'h3'):
        o, c = len(re.findall(rf'<{tag}[ >]', h)), len(re.findall(rf'</{tag}>', h))
        if o != c: errs.append(f'unbalanced {tag} {o}/{c}')
    # Zahlen (ohne Datumsnotizen der Quellen)
    core = lambda s: s.split('<h3>')[0]
    def norm(x):
        return re.sub(r'[.,:\u202f\u00a0 ]', '', x)
    from collections import Counter
    ce_, ch_ = Counter(norm(x) for x in nums(core(EN))), Counter(norm(x) for x in nums(core(h)))
    # 2 pm -> 14 Uhr (2x) ist erlaubt
    if ch_['14'] == ce_['14'] + 2 and ch_['2'] == ce_['2'] - 2:
        ch_['14'] -= 2; ch_['2'] += 2
    d1, d2 = ce_ - ch_, ch_ - ce_
    if d1 or d2: errs.append(f'numbers EN-only {dict(d1)} {lang}-only {dict(d2)}')
    return errs


if __name__ == '__main__':
    langs = sys.argv[1:] or list(STEPS)
    meta = {}
    for lang in langs:
        T = importlib.import_module(f'l_{lang}').T
        h = build(lang, T)
        errs = check(lang, h)
        seo_t = T['seo_title'] + ' | Medizin Aktuell'
        if len(seo_t) > 60: errs.append(f'seo_title {len(seo_t)}')
        if len(T['seo_desc']) > 155: errs.append(f'seo_desc {len(T["seo_desc"])}')
        if not re.fullmatch(r'[a-z0-9-]+', T['slug']): errs.append('slug')
        p = HERE / f'{lang}.html'; p.write_text(h)
        sha = hashlib.sha256(h.encode()).hexdigest()
        meta[lang] = dict(title=T['title'], slug=T['slug'], seo_title=seo_t, seo_desc=T['seo_desc'], focus=T['focus'], excerpt=T['excerpt'], sha=sha, bytes=len(h.encode()), path=str(p))
        print(lang, len(h.encode()), 'bytes', 'OK' if not errs else errs, sha)
    (HERE / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
