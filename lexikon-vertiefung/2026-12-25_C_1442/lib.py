import json,re,html
ART=re.compile(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)">(.*?)</article>',re.S)
def load(f):
    d=json.load(open(f,encoding='utf-8')); return d
def items(c):
    out=[]
    for m in ART.finditer(c):
        body=m.group(3)
        pm=re.search(r'</h2><p>(.*?)</p>',body,re.S)
        h2=re.search(r'<h2>(.*?)</h2>',body,re.S).group(1)
        txt=pm.group(1) if pm else ''
        wc=len(re.sub(r'<[^>]+>',' ',txt).split())
        out.append(dict(slug=m.group(1),a=m.group(2),name=h2,p=txt,wc=wc,start=m.start(),end=m.end()))
    return out
