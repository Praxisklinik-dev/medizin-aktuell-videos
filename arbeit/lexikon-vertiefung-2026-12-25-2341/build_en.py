import json,re
from lex import *
from en_add import ADD
d=load('en_s.json');c=d['content'];it=items(c)
out=[]
for a,b in [(829,848),(1080,1099)]:
    find=c[it[a]['start']:it[b]['end']];rep=find
    for i in range(a,b+1):
        x=it[i]
        if x['wc']>70: continue
        old='</h2><p>'+x['p']+'</p>';assert find.count(old)==1
        add=ADD[x['id']];rep=rep.replace(old,'</h2><p>'+x['p']+' '+add+'</p>')
        wc=len(re.sub('<[^>]+>','',x['p']+' '+add).split());print(i,x['id'],wc,'WARN' if wc<80 or wc>150 else '')
    ids=lambda s:re.findall(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)">',s)
    assert ids(find)==ids(rep)
    for pat in [r'<p class="ma-lex-see">.*?</p>',r'<p class="ma-lex-more">.*?</p>']:
        assert re.findall(pat,find,re.S)==re.findall(pat,rep,re.S)
    assert '\\' not in rep and rep.count('<p')==find.count('<p') and c.count(find)==1
    allad=''.join(ADD[it[i]['id']] for i in range(a,b+1) if it[i]['wc']<=70); assert '&' not in allad and '<' not in allad
    out.append(dict(find=find,replace=rep,delta=len(rep.encode())-len(find.encode())));print('block',a,b,len(find.encode()),len(rep.encode()),out[-1]['delta'])
json.dump(out,open('en_blocks.json','w'),ensure_ascii=False)
