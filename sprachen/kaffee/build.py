#!/usr/bin/env python3
# Build der Sprachfassungen für Mythos-Check Kaffee entwässert (EN 20060 / DE 20058)
import json, re, hashlib, sys, importlib
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
EN = (HERE / 'en.html').read_text()

WATER_EN = 'https://medizin-aktuell.eu/en/myth-check-2-litres-water-a-day/'
ALC_EN = 'https://medizin-aktuell.eu/en/myth-check-alcohol-keeps-you-warm/'
NOCT_EN = '/en/medical-encyclopedia/n/nocturia/'
HEAT_EN = '/en/medical-encyclopedia/h/heatstroke/'
EN_URL = 'https://medizin-aktuell.eu/en/myth-check-coffee-dehydrate/'
DE_URL = 'https://medizin-aktuell.eu/mythos-check-kaffee-entwaessert/'

# Quellen: (Autor/Herausgeber-Präfix, URL, Titel, Zusatz-Schlüssel oder fester Zusatz)
SRC = [
    ('Killer SC, Blannin AK, Jeukendrup AE: ', 'https://doi.org/10.1371/journal.pone.0084154', 'No Evidence of Dehydration with Moderate Daily Coffee Intake: A Counterbalanced Cross-Over Study in a Free-Living Population', '. PLOS ONE 2014;9(1):e84154'),
    ('EurekAlert: ', 'https://www.eurekalert.org/news-releases/641006', 'n_eurek_t', 'n_eurek'),
    ('Zhang Y et al.: ', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4725310/', 'Caffeine and diuresis during rest and exercise: A meta-analysis', '. J Sci Med Sport 2015;18(5):569–574'),
    ('Pharmazeutische Zeitung: ', 'https://www.pharmazeutische-zeitung.de/medizin2-43-2004/', 'Kaffee doch kein Flüssigkeitsräuber', 'n_pz1'),
    ('Stiftung Warentest: ', 'https://www.test.de/Richtig-trinken-Tipps-fuer-hohe-Temperaturen-1404468-0/', 'Richtig trinken: Was, wann und wie viel?', 'n_test'),
    ('Techniker Krankenkasse: ', 'https://www.tk.de/techniker/gesundheit-foerdern/gesunde-ernaehrung/trinken/sieben-kaffee-mythen-im-faktencheck-2006468', 'Lust auf Kaffee? Mythen im Faktencheck', 'n_tk'),
    ('CSS: ', 'https://www.css.ch/de/privatkunden/meine-gesundheit/ernaehrung/ernaehrungswissen/kaffee-entzieht-koerper-wasser.html', 'Ernährungsmythos: Entzieht Kaffee dem Körper Wasser?', 'n_css'),
    ('n_efsa_a', 'https://www.efsa.europa.eu/en/topics/topic/caffeine', 'Caffeine', 'n_efsa'),
    ('n_bfr_a', 'https://www.bfr.bund.de/cm/349/frequently-asked-questions-on-caffeine-and-foods-containing-caffeine-including-energy-drinks.pdf', 'Frequently asked questions on caffeine and foods containing caffeine, including energy drinks', 'n_bfr'),
    ('Maughan RJ et al.: ', 'https://pubmed.ncbi.nlm.nih.gov/26702122/', 'A randomized trial to assess the potential of different beverages to affect hydration status: development of a beverage hydration index', '. Am J Clin Nutr 2016;103(3):717–723'),
    ('Armstrong LE: ', 'https://pubmed.ncbi.nlm.nih.gov/12187618/', 'Caffeine, body fluid-electrolyte balance, and exercise performance', '. Int J Sport Nutr Exerc Metab 2002;12(2):189–206'),
    ('Pharmazeutische Zeitung: ', 'https://www.pharmazeutische-zeitung.de/ausgabe-232015/nicht-mehr-als-vier-tassen-am-tag/', 'Nicht mehr als vier Tassen am Tag', 'n_pz2'),
    ('EUFIC: ', 'https://eufic.org/en/healthy-living/article/caffeine-levels-in-different-foods-and-drinks', 'Caffeine levels in different foods and drinks', 'n_eufic'),
    ('NHS: ', 'https://www.nhs.uk/conditions/dehydration/', 'Dehydration', 'n_nhs'),
]

IFRAME_STYLE = "*{margin:0;padding:0;box-sizing:border-box}html,body{height:100%}a{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;padding:0 22px;background:#0B1629;color:#F3F5F9;font:600 17px/1.35 system-ui,-apple-system,Segoe UI,sans-serif;text-align:center;text-decoration:none}b{display:flex;align-items:center;justify-content:center;width:72px;height:72px;margin-bottom:16px;border-radius:50%;background:#C4302B;font-size:30px;color:#fff}small{display:block;margin-top:12px;font-weight:400;font-size:12px;color:#AEB9CB}"
YT = 'https://www.youtube-nocookie.com/embed/qSarmP2hNV0?autoplay=1'


def table(head, rows):
    return ('<figure class="wp-block-table"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></figure>')


def build(lang, T):
    a = lambda k: T[k]
    out = []
    out.append(f'<p><strong>{a("intro")}</strong></p>')
    out.append(f'<div class="ma-verdict" data-v="falsch"><span class="ma-verdict-label">{a("verdict_label")}</span><strong>{a("verdict")}</strong></div>')
    out.append(f'<p>{a("short")}</p>')
    assert len(T['glance']) == 5
    out.append('<aside class="ma-kasten"><p><b>' + a('glance_h') + '</b></p><ul>' + ''.join(f'<li>{x}</li>' for x in T['glance']) + '</ul></aside>')
    out.append(f'<h2>{a("h2_origin")}</h2><p>{a("p_origin1")}</p><p>{a("p_origin2")}</p>')
    out.append(f'<h2>{a("h2_research")}</h2>')
    for k in ('p_small', 'p_hydrates', 'p_experts', 'p_compare', 'p_exercise', 'p_limits'):
        lead, body = T[k]
        out.append(f'<p><b>{lead}</b> {body}</p>')
    out.append(f'<p>{a("p_limits2")}</p>')
    assert len(T['t1_rows']) == 6 and len(T['t1_head']) == 3
    out.append(f'<h2>{a("h2_caffeine")}</h2><p>{a("p_caffeine")}</p>' + table(T['t1_head'], T['t1_rows']) + f'<p>{a("p_vary")}</p>')
    assert len(T['t2_rows']) == 5 and len(T['t2_head']) == 2
    out.append(f'<h2>{a("h2_claim")}</h2>' + table(T['t2_head'], T['t2_rows']))
    p_you2 = T['p_you2'].replace('[WATER]', f'<a href="{WATER_EN}">{T["water_link"]}</a>').replace('[ALC]', f'<a href="{ALC_EN}">{T["alc_link"]}</a>')
    assert '[' not in p_you2
    p_you2 += ' ' + T['versions'].replace('[EN]', f'<a href="{EN_URL}">{T["en_name"]}</a>').replace('[DE]', f'<a href="{DE_URL}">{T["de_name"]}</a>')
    lead, body = T['p_patients']
    body = body.replace('[NOCT]', f'<a href="{NOCT_EN}">{T["noct_link"]}</a>')
    assert '[' not in body
    out.append(f'<h2>{a("h2_you")}</h2><p>{a("p_you1")}</p><p>{p_you2}</p><p><b>{lead}</b> {body}</p>')
    assert len(T['warn']) == 3
    w112 = T['warn_112'].replace('[HEAT]', f'<a href="{HEAT_EN}">{T["heat_link"]}</a>') + T.get('warn_113', '')
    assert '[' not in w112
    out.append('<aside class="ma-warn"><p class="ma-warn-h">' + a('warn_h') + '</p><ul>' + ''.join(f'<li>{x}</li>' for x in T['warn']) + f'</ul><p class="ma-warn-112">{w112}</p></aside>')
    assert len(T['faq']) == 7
    out.append('<section class="ma-faq"><p class="ma-faq-h">' + a('faq_h') + '</p>' + ''.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q, ans in T['faq']) + '</section>')
    assert len(T['ev']) == 4
    out.append(f'<aside class="ma-evidence" data-level="mittel"><p class="ma-evidence-h">{a("ev_h")}</p><p class="ma-evidence-badge">{a("ev_badge")}</p><ul>' + ''.join(f'<li><b>{l}</b> {b}</li>' for l, b in T['ev']) + f'</ul><p class="ma-evidence-note">{a("ev_note")}</p></aside>')
    out.append(f'<p><em>{a("disclaimer")}</em></p>')
    for s in (T['play'], T['play_small'], T['title']):
        assert '"' not in s, 'Anführungszeichen in srcdoc/title'
    srcdoc = f'<style>{IFRAME_STYLE}</style><a href={YT}><b>&#9654;</b>{T["play"]}<small>{T["play_small"]}</small></a>'
    out.append(f'<figure class="ma-short" style="margin:2.2rem 0"><iframe src="{YT}" srcdoc="{srcdoc}" title="{T["title"]}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="display:block;width:100%;max-width:340px;aspect-ratio:9/16;border:0;border-radius:14px;margin:0 auto"></iframe><figcaption style="text-align:center">{a("figcaption")}</figcaption></figure>')
    lis = []
    for auth, url, title, note in SRC:
        auth = T[auth] if auth.startswith('n_') else auth
        title = T[title] if title.startswith('n_') else title
        n = T[note] if note.startswith('n_') else note
        lis.append(f'<li>{auth}<a href="{url}">{title}</a>{n}</li>')
    out.append(f'<h3>{a("sources_h")}</h3><ul>' + ''.join(lis) + '</ul>')
    out.append(f'<p><em>{a("sources_checked")}</em></p>')
    return '\n'.join(out)


def nums(s):
    return re.findall(r'\d+(?:[.,:\u202f\u00a0 ]\d+)*', re.sub(r'<[^>]+>', ' ', s))


def check(lang, h):
    errs = []
    if '\\' in h: errs.append('Backslash')
    if '<script' in h.lower() or 'javascript:' in h.lower(): errs.append('script')
    if '[' in re.sub(r'<[^>]+>', '', h): errs.append('Platzhalter offen')
    ce = re.findall(r'class="([^"]+)"', EN); ch = re.findall(r'class="([^"]+)"', h)
    if ce != ch: errs.append(f'classes {ch}')
    for tag in ('p', 'li', 'details', 'h2', 'h3', 'ul', 'aside', 'section', 'figure', 'iframe', 'a', 'b', 'strong', 'em', 'table', 'tr', 'td', 'th'):
        ne, nh = len(re.findall(rf'<{tag}[ >]', EN)), len(re.findall(rf'<{tag}[ >]', h))
        if tag == 'a': ne += 2  # EN/DE-Fassung
        if ne != nh: errs.append(f'{tag}: EN {ne} / {lang} {nh}')
    for tag in ('p', 'li', 'details', 'summary', 'ul', 'aside', 'section', 'figure', 'div', 'span', 'a', 'b', 'strong', 'em', 'h2', 'h3', 'table', 'thead', 'tbody', 'tr', 'td', 'th'):
        o, c = len(re.findall(rf'<{tag}[ >]', h)), len(re.findall(rf'</{tag}>', h))
        if o != c: errs.append(f'unbalanced {tag} {o}/{c}')
    core = lambda s: s.split('<h3>')[0]
    norm = lambda x: re.sub(r'[.,:\u202f\u00a0 ]', '', x)
    ce_, ch_ = Counter(norm(x) for x in nums(core(EN))), Counter(norm(x) for x in nums(core(h)))
    ce_['999'] -= 1  # UK-Nummer nur in EN
    if lang == 'nb': ch_['113'] -= 1  # Norwegen
    for k in ('13', '4', '3', '6', '2', '10', '1'):  # Zahlwörter ↔ Ziffern
        if ch_[k] > ce_[k]: ch_[k] = ce_[k]
        if ce_[k] > ch_[k]: ce_[k] = ch_[k]
    d1, d2 = ce_ - ch_, ch_ - ce_
    if d1 or d2: errs.append(f'numbers EN-only {dict(d1)} {lang}-only {dict(d2)}')
    # Quellen-URLs identisch (bis auf PLOS → DOI)
    ue = [u for u in re.findall(r'href="([^"]+)"', EN.split('<h3>')[1]) if 'plos' not in u]
    uh = [u for u in re.findall(r'href="([^"]+)"', h.split('<h3>')[1]) if 'doi.org' not in u]
    if ue != uh: errs.append('source urls')
    return errs


if __name__ == '__main__':
    langs = sys.argv[1:] or ['tr', 'es', 'fr', 'it', 'fi', 'da', 'nb', 'sv']
    meta = json.loads((HERE / 'meta.json').read_text()) if (HERE / 'meta.json').exists() else {}
    for lang in langs:
        sys.path.insert(0, str(HERE))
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
