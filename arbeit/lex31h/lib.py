import json,re,html
ART=re.compile(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)"><h2>(.*?)</h2><p>(.*?)</p>(.*?)</article>',re.S)
def load(f):
    d=json.load(open(f));return d['content'],d.get('content_hash')
def wc(t): return len(re.sub(r'<[^>]+>',' ',t).split())
def arts(c): return list(ART.finditer(c))
