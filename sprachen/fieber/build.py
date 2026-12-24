#!/usr/bin/env python3
# Build der Sprachfassungen für Mythos-Check Fieber senken (EN 25281 / DE 25279)
import json, re, hashlib, sys, importlib
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
EN = (HERE / 'src_en.html').read_text()

FEVER = {  # Lexikon-Seite Fieber je Sprache (Protokoll)
    'tr': 'https://medizin-aktuell.eu/tr/ates-kac-derece/',
    'es': 'https://medizin-aktuell.eu/es/fiebre/',
    'fr': 'https://medizin-aktuell.eu/fr/fievre/',
    'it': 'https://medizin-aktuell.eu/it/febbre/',
    'fi': 'https://medizin-aktuell.eu/fi/kuume/',
    'da': 'https://medizin-aktuell.eu/da/feber/',
    'nb': 'https://medizin-aktuell.eu/nb/feber-og-temperatur/',
    'sv': 'https://medizin-aktuell.eu/sv/feber-och-temperatur/',
}
ANTIB_EN = 'https://medizin-aktuell.eu/en/myth-check-antibiotics-cold/'
SOUP_EN = 'https://medizin-aktuell.eu/en/myth-check-chicken-soup-cold/'
EN_URL = 'https://medizin-aktuell.eu/en/myth-check-bring-down-fever/'
DE_URL = 'https://medizin-aktuell.eu/mythos-check-fieber-senken/'

ATTR = ' target="_blank" rel="noopener"'
SRC = [  # (auth, url, title, note-key or fixed note)
    ('Deutsche Gesellschaft für Kinder- und Jugendmedizin (DGKJ): ', 'https://register.awmf.org/assets/guidelines/027-074l_S3_Fiebermanagement-Kinder-Jugendliche_2025-07.pdf', 'S3-Leitlinie Fiebermanagement bei Kindern und Jugendlichen', 'n_dgkj'),
    ('Niehues T, Krafft H, Schemmer J, Schwarz S, Möhler R, Martin D: ', 'https://di.aerzteblatt.de/int/archive/article/249395', 'The Outpatient Management of Fever in Children and Adolescents', '. Dtsch Arztebl Int 2026; 123: 226–230'),
    ('aponet.de: ', 'https://www.aponet.de/artikel/neue-leitlinie-fieber-bei-kindern-muss-man-nicht-immer-senken-32182', 'Neue Leitlinie: Fieber bei Kindern muss man nicht immer senken', 'n_aponet'),
    ('Deutsches Ärzteblatt: ', 'https://www.aerzteblatt.de/news/s3-leitlinie-zum-fiebermanagement-bei-kindern-und-jugendlichen-veroffentlicht-4a53b990-b042-4d47-853f-42c73f8ea4e1', 'S3-Leitlinie zum Fiebermanagement bei Kindern und Jugendlichen veröffentlicht', 'n_aerzteblatt'),
    ('NICE: ', 'https://www.nice.org.uk/guidance/ng143/chapter/Recommendations', 'Fever in under 5s: assessment and initial management (NG143), recommendations 1.6 Antipyretic interventions', ''),
    ('SULLIVAN', None, None, None),
    ('Offringa M, Newton R, Nevitt SJ, Vraka K: ', 'https://www.cochrane.org/evidence/CD003031_prophylactic-drug-management-febrile-seizures-children', 'Prophylactic drug management for febrile seizures in children', '. Cochrane Database Syst Rev 2021, Issue 6, CD003031'),
    ('Schmitt BD: ', 'https://jamanetwork.com/journals/jamapediatrics/fullarticle/509031', 'Fever Phobia: Misconceptions of Parents About Fevers', '. Am J Dis Child 1980; 134(2): 176–181'),
    ('Crocetti et al.: ', 'https://www.qxmd.com/r/11389237', 'Fever phobia revisited: have parental misconceptions about fever changed in 20 years?', ' Pediatrics 2001'),
    ('NHS: ', 'https://www.nhs.uk/symptoms/fever-in-adults', 'High temperature (fever) in adults', 'n_nhs'),
]
AFP_URL = 'https://www.aafp.org/pubs/afp/issues/2012/0301/p518.html'

IFRAME_STYLE = "*{margin:0;padding:0;box-sizing:border-box}html,body{height:100%}a{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;padding:0 22px;background:#0B1629;color:#F3F5F9;font:600 17px/1.35 system-ui,-apple-system,Segoe UI,sans-serif;text-align:center;text-decoration:none}b{display:flex;align-items:center;justify-content:center;width:72px;height:72px;margin-bottom:16px;border-radius:50%;background:#C4302B;font-size:30px;color:#fff}small{display:block;margin-top:12px;font-weight:400;font-size:12px;color:#AEB9CB}"
YT = 'https://www.youtube-nocookie.com/embed/_gZjdlKHwrM?autoplay=1'


def build(lang, T):
    a = lambda k: T[k]
    extra112 = T.get('warn_113', '')
    out = []
    out.append(f'<p><strong>{a("intro")}</strong></p>\n')
    out.append(f'<div class="ma-verdict" data-v="falsch"><span class="ma-verdict-label">{a("verdict_label")}</span><strong>{a("verdict")}</strong></div>\n')
    out.append(f'<p><b>{a("short_lead")}</b> {a("short")}</p>\n')
    out.append('<aside class="ma-kasten"><p><b>' + a('glance_h') + '</b></p><ul>' + ''.join(f'<li>{x}</li>' for x in T['glance']) + '</ul></aside>\n')
    out.append(f'<h2>{a("h2_origin")}</h2>\n<p>{a("p_origin1")}</p>\n<p>{a("p_origin2")}</p>\n')
    out.append(f'<h2>{a("h2_research")}</h2>\n')
    for k in ('p_helper', 'p_noprotect', 'p_seizure', 'p_temp', 'p_limits'):
        lead, body = T[k]
        out.append(f'<p><b>{lead}</b> {body}</p>\n')
    p_you = (T['p_you']
             .replace('[FEVER]', f'<a href="{FEVER[lang]}">{T["fever_link"]}</a>')
             .replace('[ANTIB]', f'<a href="{ANTIB_EN}">{T["antib_link"]}</a>')
             .replace('[SOUP]', f'<a href="{SOUP_EN}">{T["soup_link"]}</a>'))
    assert '[' not in p_you, p_you
    p_you += ' ' + T['versions'].replace('[EN]', f'<a href="{EN_URL}">{T["en_name"]}</a>').replace('[DE]', f'<a href="{DE_URL}">{T["de_name"]}</a>')
    out.append(f'<h2>{a("h2_you")}</h2>\n<p>{p_you}</p>\n')
    out.append('<aside class="ma-warn"><p class="ma-warn-h">' + a('warn_h') + '</p><ul>' + ''.join(f'<li>{x}</li>' for x in T['warn']) + f'</ul><p class="ma-warn-112">{a("warn_112")}{extra112}</p></aside>\n')
    out.append('<section class="ma-faq"><p class="ma-faq-h">' + a('faq_h') + '</p>' + ''.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q, ans in T['faq']) + '</section>\n')
    out.append(f'<p>{a("disclaimer")}</p>\n')
    for s in (T['play'], T['play_small'], T['title']):
        assert '"' not in s, 'Anführungszeichen in srcdoc/title'
    srcdoc = f'<style>{IFRAME_STYLE}</style><a href={YT}><b>&#9654;</b>{T["play"]}<small>{T["play_small"]}</small></a>'
    out.append(f'<figure class="ma-short" style="margin:2.2rem 0"><iframe src="{YT}" srcdoc="{srcdoc}" title="{T["title"]}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="display:block;width:100%;max-width:340px;aspect-ratio:9/16;border:0;border-radius:14px;margin:0 auto"></iframe><figcaption style="text-align:center">{a("figcaption")}</figcaption></figure>')
    lis = []
    for auth, url, title, note in SRC:
        if auth == 'SULLIVAN':
            lis.append(f'<li>Sullivan JE, Farrar HC et al.: Clinical Report – Fever and Antipyretic Use in Children. Pediatrics 2011; 127: 580–587; {T["n_summary"]} <a href="{AFP_URL}"{ATTR}>American Family Physician 2012; 85(5): 518–519</a></li>')
            continue
        n = T[note] if note.startswith('n_') else note
        lis.append(f'<li>{auth}<a href="{url}"{ATTR}>{title}</a>{n}</li>\n')
    out.append(f'<h3>{a("sources_h")}</h3>\n<ul>\n' + ''.join(lis) + '</ul>')
    return ''.join(out)


def nums(s):
    return re.findall(r'\d+(?:[.,:\u202f\u00a0 ]\d+)*', re.sub(r'<[^>]+>', ' ', s))


def check(lang, h):
    errs = []
    if '\\' in h: errs.append('Backslash')
    if '<script' in h.lower() or 'javascript:' in h.lower(): errs.append('script')
    ce = re.findall(r'class="([^"]+)"', EN); ch = re.findall(r'class="([^"]+)"', h)
    if ce != ch: errs.append(f'classes {ch}')
    for tag in ('p', 'li', 'details', 'h2', 'h3', 'ul', 'aside', 'section', 'figure', 'iframe', 'a', 'b', 'strong', 'em'):
        ne, nh = len(re.findall(rf'<{tag}[ >]', EN)), len(re.findall(rf'<{tag}[ >]', h))
        if tag == 'a': ne += 2  # EN/DE-Fassung
        if ne != nh: errs.append(f'{tag}: EN {ne} / {lang} {nh}')
    for tag in ('p', 'li', 'details', 'summary', 'ul', 'aside', 'section', 'figure', 'div', 'span', 'a', 'b', 'strong', 'em', 'h2', 'h3'):
        o, c = len(re.findall(rf'<{tag}[ >]', h)), len(re.findall(rf'</{tag}>', h))
        if o != c: errs.append(f'unbalanced {tag} {o}/{c}')
    core = lambda s: s.split('<h3>')[0]
    def norm(x):
        return re.sub(r'[.,:\u202f\u00a0 ]', '', x)
    ce_, ch_ = Counter(norm(x) for x in nums(core(EN))), Counter(norm(x) for x in nums(core(h)))
    if lang == 'nb': ch_['113'] -= 1
    d1, d2 = ce_ - ch_, ch_ - ce_
    if d1 or d2: errs.append(f'numbers EN-only {dict(d1)} {lang}-only {dict(d2)}')
    for u in re.findall(r'href="([^"]+)"', EN):
        if u.startswith('http') and u not in h: errs.append(f'missing source {u}')
    if 'Medizinisch geprüft' in h or 'ärztlich verantwortet' in h: errs.append('forbidden phrase')
    return errs


if __name__ == '__main__':
    langs = sys.argv[1:] or list(FEVER)
    meta = json.loads((HERE / 'meta.json').read_text()) if (HERE / 'meta.json').exists() else {}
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
