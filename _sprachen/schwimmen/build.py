import sys, re, string, importlib, hashlib, html.parser
LINKS = {
    '@D1': '/en/medical-encyclopedia/d/#drowning',
    '@S1': '/en/medical-encyclopedia/s/#side-stitch',
    '@D2': '/en/medical-encyclopedia/d/drowning/',
    '@H1': '/en/medical-encyclopedia/h/hypothermia/',
    '@H2': '/en/medical-encyclopedia/h/#hypoglycaemia',
    '@C1': 'https://medizin-aktuell.eu/en/myth-check-cold-weather-sick/',
    '@C2': 'https://medizin-aktuell.eu/en/myth-check-sugar-hyperactive/',
}
tpl = string.Template(open('tpl.html', encoding='utf-8').read())

def tags(s):
    out = []
    class P(html.parser.HTMLParser):
        def handle_starttag(self, t, a):
            d = dict(a); out.append((t, d.get('class'), d.get('href')))
    P().feed(s); return out

def check(s, ref):
    assert '\\' not in s, 'backslash'
    assert '<script' not in s.lower(), 'script'
    assert '$' not in s, 'unfilled'
    a, b = tags(s), tags(ref)
    assert [x[:2] for x in a] == [x[:2] for x in b], 'tag structure differs'
    assert [x[2] for x in a] == [x[2] for x in b], 'links differ'
    for blk in ('ma-verdict', 'ma-kasten', 'ma-warn', 'ma-faq', 'ma-evidence', 'wp-block-table'):
        assert s.count(blk) == ref.count(blk), blk
    assert s.count('<!-- wp:') == ref.count('<!-- wp:')
    nums = lambda t: sorted(re.findall(r'\d+', re.sub(r'<[^>]+>', ' ', t)))
    return nums(s), nums(ref)

ref = open('/tmp/claude-0/-home-claude-medizin-aktuell-videos/2f686de5-342e-50d3-98b1-7e1c63c01365/scratchpad/en.html', encoding='utf-8').read()
for lang in sys.argv[1:]:
    m = importlib.import_module('l_' + lang)
    d = dict(m.L)
    s = tpl.substitute(d)
    for k, v in LINKS.items():
        s = s.replace('"' + k + '"', '"' + v + '"')
    a, b = check(s, ref)
    from collections import Counter
    extra = Counter(a) - Counter(b); miss = Counter(b) - Counter(a)
    open(lang + '.html', 'w', encoding='utf-8').write(s)
    h = hashlib.sha256(s.encode()).hexdigest()
    print(lang, len(s.encode()), h, 'extra', dict(extra), 'missing', dict(miss))
    for k in ('title', 'seo_title', 'desc', 'kw', 'slug', 'excerpt'):
        print('  ', k, len(m.M[k]), m.M[k])
