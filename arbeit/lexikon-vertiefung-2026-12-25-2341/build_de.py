import json,re,sys
from lex import *
from de_add import ADD
d=load('s_page.json');c=d['content'];it=items(c)
blocks=[(280,289),(290,299),(300,309),(310,319)]
out=[]
for a,b in blocks:
    find=c[it[a]['start']:it[b]['end']]
    rep=find
    for i in range(a,b+1):
        x=it[i];old='</h2><p>'+x['p']+'</p>'
        assert find.count(old)==1,(x['id'])
        add=ADD[x['id']]
        new='</h2><p>'+x['p']+' '+add+'</p>'
        rep=rep.replace(old,new)
        wc=len(re.sub('<[^>]+>','',x['p']+' '+add).split())
        print(i,x['id'],wc, 'WARN' if wc<80 or wc>150 else '')
    # checks
    ids=lambda s:re.findall(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)">',s)
    assert ids(find)==ids(rep)
    for pat in [r'<p class="ma-lex-see">.*?</p>',r'<p class="ma-lex-more">.*?</p>']:
        assert re.findall(pat,find,re.S)==re.findall(pat,rep,re.S)
    assert '\\' not in rep and rep.count('<p')==find.count('<p') and rep.count('</p>')==find.count('</p>')
    assert '&' not in ''.join(ADD[it[i]['id']] for i in range(a,b+1)) and '<' not in ''.join(ADD[it[i]['id']] for i in range(a,b+1))
    assert c.count(find)==1
    out.append(dict(find=find,replace=rep,delta=len(rep.encode())-len(find.encode())))
    print('block',a,b,len(find.encode()),out[-1]['delta'])
json.dump(out,open('de_blocks.json','w'),ensure_ascii=False)
