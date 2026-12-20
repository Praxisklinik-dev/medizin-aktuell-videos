import json,re,sys,importlib
sys.path.insert(0,'.')
from de_add import ADD
c=json.load(open('de_r.json'))['content']
pat=re.compile(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)"><h2>(.*?)</h2><p>(.*?)</p>',re.S)
arts=list(pat.finditer(c))
def wc(t): return len(re.sub('<[^>]+>','',t).split())
blocks=[]
for b in range(4):
    idx=range(200+b*10,210+b*10)
    s=arts[idx[0]].start(4); e=arts[idx[-1]].end(4)
    find=c[s:e]; rep=find
    # rebuild by pieces
    out=[];pos=s
    for i in idx:
        a=arts[i]; slug=a.group(1); assert slug in ADD,slug
        new=a.group(4)+' '+ADD[slug]
        n=wc(new); assert 80<=n<=155,(slug,n)
        out.append(c[pos:a.start(4)]); out.append(new); pos=a.end(4)
    out.append(c[pos:e]); rep=''.join(out)
    assert '\\' not in rep and rep.count('<article')==find.count('<article')
    assert re.findall(r'id="[^"]+" data-a="[^"]*"',find)==re.findall(r'id="[^"]+" data-a="[^"]*"',rep)
    assert re.findall(r'<p class="ma-lex-(?:see|more)">.*?</p>',find)==re.findall(r'<p class="ma-lex-(?:see|more)">.*?</p>',rep)
    assert c.count(find)==1
    assert rep.count('<p>')==find.count('<p>') and rep.count('</p>')==find.count('</p>')
    json.dump({'find':find,'replace':rep},open(f'blk{b}.json','w'),ensure_ascii=False)
    print(b,len(find.encode()),len(rep.encode()),len(rep.encode())-len(find.encode()))
print(sorted((wc(arts[i].group(4)+' '+ADD[arts[i].group(1)]),arts[i].group(1)) for i in range(200,240))[:3])
