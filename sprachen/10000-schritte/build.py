import json, sys, re, hashlib, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
LINKS = {
 'tr': ('/tr/beynin-yuzde-10-efsanesi/', '/tr/yemekten-sonra-yuzmek/'),
 'es': ('/es/usamos-solo-10-por-ciento-cerebro/', '/es/nadar-despues-de-comer/'),
 'fr': ('/fr/utilise-t-on-10-pour-cent-du-cerveau/', '/fr/nager-apres-manger/'),
 'it': ('/it/usiamo-solo-10-per-cento-del-cervello/', '/it/nuotare-dopo-mangiato/'),
 'fi': ('/fi/kaytammeko-aivoista-vain-10-prosenttia/', '/fi/uiminen-syomisen-jalkeen/'),
 'da': ('/da/bruger-vi-kun-10-procent-af-hjernen/', '/da/svomme-efter-maden/'),
 'nb': ('/nb/bruker-vi-bare-10-prosent-av-hjernen/', '/nb/svomme-etter-maten/'),
 'sv': ('/sv/anvander-vi-bara-10-procent-av-hjarnan/', '/sv/simma-efter-maten/'),
}
EN_URL = 'https://medizin-aktuell.eu/en/myth-check-10000-steps/'
DE_URL = 'https://medizin-aktuell.eu/mythos-check-10000-schritte/'

TPL = '''<p><strong>{{intro}}</strong></p>
<div class="ma-verdict" data-v="teilweise"><span class="ma-verdict-label">{{verdict_label}}</span><strong>{{verdict}}</strong></div>
<p>{{inshort}}</p>
<aside class="ma-kasten"><p><b>{{glance_h}}</b></p><ul><li>{{g1}}</li><li>{{g2}}</li><li>{{g3}}</li><li>{{g4}}</li><li>{{g5}}</li></ul></aside>
<h2>{{h2a}}</h2>
<p>{{o1}}</p>
<p>{{o2}}</p>
<h2>{{h2b}}</h2>
<p><b>{{r1b}}</b> {{r1}}</p>
<p><b>{{r2b}}</b> {{r2}}</p>
<p><b>{{r3b}}</b> {{r3}}</p>
<p><b>{{r4b}}</b> {{r4}}</p>
<h2>{{h2c}}</h2>
<p>{{m1}}</p>
<p>{{m2}}</p>
<section class="ma-faq"><p class="ma-faq-h">{{faq_h}}</p><details><summary>{{q1}}</summary><p>{{a1}}</p></details><details><summary>{{q2}}</summary><p>{{a2}}</p></details><details><summary>{{q3}}</summary><p>{{a3}}</p></details><details><summary>{{q4}}</summary><p>{{a4}}</p></details><details><summary>{{q5}}</summary><p>{{a5}}</p></details></section>
<aside class="ma-evidence" data-level="mittel"><p class="ma-evidence-h">{{ev_h}}</p><p class="ma-evidence-badge">{{ev_badge}}</p><ul><li><b>{{ev_l1}}</b> {{ev_t1}}</li><li><b>{{ev_l2}}</b> {{ev_t2}}</li><li><b>{{ev_l3}}</b> {{ev_t3}}</li></ul><p class="ma-evidence-note">{{ev_note}}</p></aside>
<p><em>{{disclaimer}}</em></p>
<figure class="ma-short" style="margin:2.2rem 0"><iframe src="https://www.youtube-nocookie.com/embed/x1P4wh2D3dU?autoplay=1" srcdoc="<style>*{margin:0;padding:0;box-sizing:border-box}html,body{height:100%}a{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;padding:0 22px;background:#0B1629;color:#F3F5F9;font:600 17px/1.35 system-ui,-apple-system,Segoe UI,sans-serif;text-align:center;text-decoration:none}b{display:flex;align-items:center;justify-content:center;width:72px;height:72px;margin-bottom:16px;border-radius:50%;background:#C4302B;font-size:30px;color:#fff}small{display:block;margin-top:12px;font-weight:400;font-size:12px;color:#AEB9CB}</style><a href=https://www.youtube-nocookie.com/embed/x1P4wh2D3dU?autoplay=1><b>&#9654;</b>{{play}}<small>{{play_small}}</small></a>" title="{{fig_title}}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="display:block;width:100%;max-width:340px;aspect-ratio:9/16;border:0;border-radius:14px;margin:0 auto"></iframe><figcaption style="text-align:center">{{figcap}}</figcaption></figure>
<h3>{{src_h}}</h3>
<ul><li>The Lancet (EurekAlert): <a href="https://www.eurekalert.org/news-releases/1092050">{{s1}} Ding D et al., Daily steps and health outcomes in adults: a systematic review and dose-response meta-analysis</a>. The Lancet Public Health 2025 ({{s1d}})</li><li>University of Sydney (ScienceDaily): <a href="https://www.sciencedaily.com/releases/2025/07/250726234359.htm">{{s2}}</a> ({{s2d}})</li><li>HealthDay (Drugs.com): <a href="https://www.drugs.com/news/7-000-steps-per-day-tied-clinically-meaningful-benefits-health-outcomes-126009.html">7,000 Steps Per Day Tied to Clinically Meaningful Benefits in Health Outcomes</a> ({{s3d}})</li><li>Paluch AE et al.: <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC9289978/">Daily steps and all-cause mortality: a meta-analysis of 15 international cohorts</a>. Lancet Public Health 2022;7(3):e219–e228</li><li>Lee IM et al.: <a href="https://pubmed.ncbi.nlm.nih.gov/31141585/">Association of Step Volume and Intensity With All-Cause Mortality in Older Women</a>. JAMA Intern Med 2019;179(8):1105–1112</li><li>Harvard Health Publishing: <a href="https://www.health.harvard.edu/blog/10000-steps-a-day-or-fewer-2019071117305">10,000 steps a day – or fewer?</a> (Steve Calechman, {{s6d}})</li><li>Apotheken Umschau: <a href="https://www.apotheken-umschau.de/gesund-bleiben/sport-und-bewegung/10000-schritte-pro-tag-so-viel-bewegung-ist-wirklich-sinnvoll-1182717.html">Täglich 10.000 Schritte? Wie viel Bewegung wirklich sinnvoll ist</a> ({{s7d}})</li><li>World Health Organization (WHO): <a href="https://www.who.int/news-room/fact-sheets/detail/physical-activity">Physical activity – Fact sheet</a> ({{s8d}})</li><li>Ding D et al.: <a href="https://doi.org/10.1016/S2468-2667(25)00164-1">Daily steps and health outcomes in adults: a systematic review and dose-response meta-analysis</a>. The Lancet Public Health 2025, DOI 10.1016/S2468-2667(25)00164-1</li></ul>'''

def build(lang):
    spec = importlib.util.spec_from_file_location('L', os.path.join(HERE, lang + '.py'))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    L = dict(mod.L)
    brain, swim = LINKS[lang]
    L['m2'] = L['m2'].replace('{BRAIN}', 'https://medizin-aktuell.eu' + brain).replace('{SWIM}', 'https://medizin-aktuell.eu' + swim).replace('{EN}', EN_URL).replace('{DE}', DE_URL)
    out = TPL
    missing = []
    def rep(m):
        k = m.group(1)
        if k not in L: missing.append(k); return m.group(0)
        return L[k]
    out = re.sub(r'\{\{(\w+)\}\}', rep, out)
    if lang in ('fr','fi','nb','sv'):
        out = re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', out)
        out = re.sub(r'(?<=\d) (?=%)', '\u00a0', out)
    assert not missing, missing
    assert '{{' not in out and '{BRAIN}' not in out and '{EN}' not in out
    assert '\\' not in out, 'backslash'
    assert '<script' not in out.lower()
    path = os.path.join(HERE, 'out_' + lang + '.html')
    open(path, 'w', encoding='utf-8').write(out)
    en = open(os.path.join(HERE, 'en.html'), encoding='utf-8').read()
    for tag in ['ma-verdict', 'ma-kasten', 'ma-faq', '<details>', 'ma-evidence', 'ma-short', '<h2', '<h3', '<a href', '<li>', '<p>', '<b>']:
        assert out.count(tag) == en.count(tag) + (2 if tag=='<a href' else 0), (tag, out.count(tag), en.count(tag))
    from html.parser import HTMLParser
    class P(HTMLParser):
        def __init__(s): super().__init__(); s.stack=[]; s.err=None
        def handle_starttag(s,t,a):
            if t not in ('br','img','meta','link','input','hr'): s.stack.append(t)
        def handle_endtag(s,t):
            if not s.stack or s.stack[-1]!=t: s.err=(t, s.stack[-3:])
            else: s.stack.pop()
    p=P(); p.feed(out); assert p.err is None and not p.stack, (p.err, p.stack)
    meta = {k: L[k] for k in ('title','seo_title','seo_desc','focus','slug','excerpt')}
    full_title = meta['seo_title'] + ' | Medizin Aktuell'
    assert len(full_title) <= 60, (lang, len(full_title))
    assert len(meta['seo_desc']) <= 155, (lang, len(meta['seo_desc']))
    assert re.fullmatch(r'[a-z0-9-]+', meta['slug'])
    sha = hashlib.sha256(open(path,'rb').read()).hexdigest()
    print(lang, 'OK', len(out), 'bytes', 'sha256:' + sha + ':' + path)
    print(json.dumps(meta, ensure_ascii=False))

if __name__ == '__main__':
    for lang in sys.argv[1:]:
        build(lang)
