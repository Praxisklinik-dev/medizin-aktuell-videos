import json,re,sys
from lib import *
def build(f,adds,blocks,tag):
    d=load(f); c=d['content']; it=items(c); res=[]
    for bi,(a,b) in enumerate(blocks):
        seg=c[it[a]['start']:it[b]['end']]; new=seg
        out=[]
        off=it[a]['start']
        pieces=[];last=0
        for i in range(a,b+1):
            x=it[i]; s=x['slug']
            art=c[x['start']:x['end']]
            if s in adds:
                assert x['wc']<=70,(s,x['wc'])
                old='</h2><p>'+x['p']+'</p>'
                assert art.count(old)==1,s
                np_=x['p']+' '+adds[s]
                wc=len(re.sub(r'<[^>]+>',' ',np_).split())
                out.append((s,wc))
                art2=art.replace(old,'</h2><p>'+np_+'</p>')
            else: art2=art
            pieces.append(c[x['start'] if i==a else it[i-1]['end']:x['start']] if i>a else '')
            pieces.append(art2)
        new=''.join(pieces)
        # trim common prefix/suffix
        p=0
        while p<min(len(seg),len(new)) and seg[p]==new[p]: p+=1
        p=seg.rfind('</h2><p>',0,p+1)
        q=0
        while q<min(len(seg),len(new))-p and seg[-1-q]==new[-1-q]: q+=1
        fe=len(seg)-q; ne=len(new)-q
        # extend to </p>
        k=seg.find('</p>',fe-4) if not seg[fe-4:fe]=='</p>' else fe-4
        fe2=seg.find('</p>',fe-4)+4; ext=fe2-fe
        find=seg[p:fe2]; rep=new[p:ne+ext]
        assert c.count(find)==1
        assert '\\' not in rep
        # checks
        oi=items(seg); ni=items(new)
        assert [(x['slug'],x['a']) for x in oi]==[(x['slug'],x['a']) for x in ni]
        for t in ['ma-lex-see','ma-lex-more','<article','</article>','<p','</p>']:
            assert seg.count(t)==new.count(t),t
        assert c.replace(find,rep).count('<article')==c.count('<article')
        delta=len(rep.encode())-len(find.encode())
        json.dump({'find':find,'replace':rep},open(f'{tag}_b{bi}.json','w',encoding='utf-8'),ensure_ascii=False)
        print(tag,bi,a,b,'find',len(find.encode()),'delta',delta,'wc',min(w for _,w in out),max(w for _,w in out),len(out))
        res.append(delta)
    print('total',sum(res),'targets',sum(1 for x in it if x['slug'] in adds))
