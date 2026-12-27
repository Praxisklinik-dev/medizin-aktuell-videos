import json,re,sys
sys.path.insert(0,'.')
from add import ADD
c=json.load(open('s.json'))['content']
arts=list(re.finditer(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]+)"><h2>(.*?)</h2><p>(.*?)</p>',c))
def wc(s): return len(re.sub('<[^>]+>','',s).split())
W=[(748,767),(768,783)]
out=[]
for a,b in W:
    tg=[i for i in range(a,b+1) if wc(arts[i].group(4))<=70]
    assert all(arts[i].group(1) in ADD for i in tg), [arts[i].group(1) for i in tg if arts[i].group(1) not in ADD]
    st=arts[tg[0]].start(3)-4  # at <h2>
    en=arts[tg[-1]].end(4)+4    # after </p>
    find=c[st:en]
    assert c[en-4:en]=='</p>' and c[st:st+4]=='<h2>'
    rep=find
    # replace from last to first
    for i in reversed(tg):
        m=arts[i]; o=m.group(4); n=o+' '+ADD[m.group(1)]
        t=wc(n); assert 80<=t<=150,(m.group(1),t)
        s0=m.start(4)-st; e0=m.end(4)-st
        rep=rep[:s0]+n+rep[e0:]
    assert c.count(find)==1
    assert '\\' not in rep and '[REDACTED]' not in find
    # checks
    f=lambda x:(re.findall(r'<article[^>]*>',x),re.findall(r'<p class="ma-lex-(?:see|more)">.*?</p>',x),x.count('<p'),x.count('</p>'),x.count('<h2>'))
    assert f(find)==f(rep)
    new=c.replace(find,rep)
    assert len(re.findall('<article',new))==1920 and new.count('<!--MA-LEX-ADD-->')==c.count('<!--MA-LEX-ADD-->')
    from html.parser import HTMLParser
    d=len(rep.encode())-len(find.encode())
    print(a,b,len(tg),'find',len(find.encode()),'delta',d,'words',[wc(arts[i].group(4)+' '+ADD[arts[i].group(1)]) for i in tg])
    out.append({'find':find,'replace':rep,'delta':d,'n':len(tg)})
json.dump(out,open('jobs.json','w'),ensure_ascii=False)
