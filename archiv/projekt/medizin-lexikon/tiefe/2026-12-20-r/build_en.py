import json,re,sys
sys.path.insert(0,'.')
from en_add import EN
c=json.load(open('en_r.json'))['content']
arts=list(re.finditer(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)"><h2>(.*?)</h2><p>(.*?)</p>',c,re.S))
wc=lambda t:len(re.sub('<[^>]+>','',t).split())
for n,(a0,a1) in enumerate([(171,197),(310,325)]):
    tg=[i for i in range(a0,a1+1) if arts[i].group(1) in EN]
    s=arts[tg[0]].start(3)-4; e=arts[tg[-1]].end(4)
    out=[];pos=s
    for i in tg:
        a=arts[i]; new=a.group(4)+' '+EN[a.group(1)]; w=wc(new); assert 80<=w<=150,(a.group(1),w)
        out+= [c[pos:a.start(4)],new]; pos=a.end(4)
    out.append(c[pos:e]); find=c[s:e]; rep=''.join(out)
    assert c.count(find)==1 and '\\' not in rep
    assert re.findall(r'id="[^"]+" data-a="[^"]*"',find)==re.findall(r'id="[^"]+" data-a="[^"]*"',rep)
    assert re.findall(r'<p class="ma-lex-(?:see|more)">.*?</p>',find)==re.findall(r'<p class="ma-lex-(?:see|more)">.*?</p>',rep)
    json.dump({'find':find,'replace':rep},open(f'en{n}.json','w'),ensure_ascii=False)
    print(n,len(tg),len(find.encode()),len(rep.encode())-len(find.encode()))
print(set(EN)-{a.group(1) for a in arts})
