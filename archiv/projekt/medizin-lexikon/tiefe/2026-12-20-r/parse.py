import json,re,sys
d=json.load(open(sys.argv[1])); c=d['content']
print(len(c.encode()), d['content_hash'])
arts=list(re.finditer(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)"><h2>(.*?)</h2><p>(.*?)</p>',c,re.S))
print(len(arts), c.count('<article'))
def wc(t): return len(re.sub('<[^>]+>','',t).split())
short=[(i,a.group(1),wc(a.group(4))) for i,a in enumerate(arts) if wc(a.group(4))<=70]
print('short',len(short)); print(short[:50])
