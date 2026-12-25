import json,re,html
def load(p):
    d=json.load(open(p)); return d
ART=re.compile(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)">(.*?)</article>',re.S)
def items(c):
    out=[]
    for m in ART.finditer(c):
        body=m.group(3)
        pm=re.search(r'</h2>\s*<p>(.*?)</p>',body,re.S)
        h=re.search(r'<h2>(.*?)</h2>',body,re.S)
        t=re.sub('<[^>]+>','',pm.group(1)) if pm else ''
        out.append(dict(id=m.group(1),a=m.group(2),name=h.group(1) if h else '',p=pm.group(1) if pm else None,wc=len(t.split()),start=m.start(),end=m.end(),body=body))
    return out
