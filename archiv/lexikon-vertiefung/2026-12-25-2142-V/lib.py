import json,re
ART=re.compile(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)"><h2>(.*?)</h2><p>(.*?)</p>(.*?)</article>',re.S)
def load(f):
    d=json.load(open(f)); return d,d['content']
def arts(c):
    return [(m.group(1),m.group(3),m.group(4),m.start(),m.end(),m) for m in ART.finditer(c)]
def wc(t): return len(re.sub('<[^>]+>','',t).split())
