# Lauf 05.11.2026 P/Q: build.py + want.py + jobs.py (lokal in einer Datei abgelegt; zum Wiederverwenden in drei Dateien trennen)
# ===== build.py
import json,html,collections,sys
sys.path.insert(0,'.')
from en_common import slug, letter, BASE
src={x['s']:x for x in json.load(open('src_all.json'))}
m=json.load(open('map_raw.txt')); idx=json.load(open('idx.json'))
names={e[3]:e[0] for e in idx}; exist={e[3]:e[2] for e in idx}
tr={}
for i in range(12):
    s_rows=[l.split('\t')[0] for l in open('tr/src_%02d.tsv'%i).read().splitlines()]
    t_rows=[l.split('\t') for l in open('tr/tr_%02d.tsv'%i).read().splitlines() if l.strip()]
    assert [r[0] for r in t_rows]==s_rows,(i)
    for s,n,x in t_rows: tr[s]=(n.strip(),x.strip())
errs=[];new={};alias={};newmap=dict(m)
for s,(n,x) in tr.items():
    es=slug(n); L=letter(n)
    if L=='0' or '"' in n or '\\' in n+x or len(x)<40 or '<' in n+x: errs.append((s,n,x[:40]))
    if es in exist: alias[s]=(exist[es],es); newmap[s]=[exist[es],es]; continue
    if es in new: alias[s]=(new[es]['L'],es); newmap[s]=[new[es]['L'],es]; continue
    new[es]=dict(de=s,name=n,slug=es,L=L,a=src[s]['a'],text=x,see=src[s]['see'],more=src[s]['more'],den=src[s]['n'])
    newmap[s]=[L,es]; names[es]=n
MORE={"/medizin-lexikon/parkinson/":("Parkinson's Disease","/en/parkinsons-disease-symptoms-diagnosis-and-treatment/"),
"/medizin-lexikon/parodontitis/":("Periodontitis","/en/periodontitis-causes-signs-and-treatment/"),
"/medizin-lexikon/pcos/":("Polycystic Ovary Syndrome (PCOS)","/en/polycystic-ovary-syndrome-pcos-signs-and-treatment/"),
"/medizin-lexikon/psoriasis/":("Psoriasis","/en/psoriasis-causes-and-treatment/")}
def item(e):
    h='<article class="ma-lex-item" id="%s" data-a="%s"><h2>%s</h2><p>%s</p>'%(e['slug'],e['a'],html.escape(e['name'],False),html.escape(e['text'],False))
    see=[];seen=set()
    for t in e['see']:
        if t in newmap and newmap[t][1]!=e['slug'] and newmap[t][1] not in seen:
            seen.add(newmap[t][1]); see.append(newmap[t])
    e['nsee']=len(see)
    if see: h+='<p class="ma-lex-see">See also: '+', '.join('<a href="%s%s/#%s">%s</a>'%(BASE,L,sl,html.escape(names[sl],False)) for L,sl in see)+'</p>'
    if e['more'] in MORE:
        lab,u=MORE[e['more']]; h+='<p class="ma-lex-more"><a href="%s">In depth: %s →</a></p>'%(u,html.escape(lab,False)); e['hasmore']=1
    return h+'</article>'
if __name__=='__main__':
    print('tr',len(tr),'new',len(new),'alias',len(alias)); print('errs',errs[:20])
    for s,v in alias.items(): print('ALIAS',s,'->',v, tr[s][0])
# ===== want.py
import json,collections,sys
sys.path.insert(0,'.')
from parse import parse
from build import newmap,new,m
de={}
for L in 'abcdefghiklmno':
    for x in parse(json.load(open('de_%s.json'%L))['content']): de[x['s']]=x['see']
for x in parse(json.load(open('de_p.json'))['content']): de[x['s']]=x['see']
from qj import Q,J
for s,a,n,see,t in Q+J: de[s]=see
newslugs=set(new)
want=collections.defaultdict(list)
for s,see in de.items():
    if s not in m: continue   # only OLD EN entries (existing before this run)
    key=tuple(m[s])
    if key[1] in newslugs: continue
    for t in see:
        if t in newmap and tuple(newmap[t])!=key and tuple(newmap[t]) not in want[key]:
            want[key].append(tuple(newmap[t]))
# ===== jobs.py
import json,re,html,collections,os,sys
sys.path.insert(0,'.')
from build import new,item,names,newmap
from want import want
BASE='/en/medical-encyclopedia/'
IDS=dict(zip('abcdefghijklmnopqrstuvwxyz',[5572,5574,5575,5576,5577,5578,5579,5580,5581,5582,5583,5584,5585,5586,5587,5588,5589,5590,5591,5592,5593,5594,5595,5596,5597,5598]))
MK='<!--MA-LEX-ADD-->'
by=collections.defaultdict(list)
for e in new.values(): by[e['L']].append(e)
os.makedirs('jobs',exist_ok=True)
stats={}; seetot=0; moretot=0
for L in sorted(set(by)|{f[0] for f in os.listdir('en')}):
    es=sorted(by.get(L,[]),key=lambda e:e['slug'])
    items=[item(e) for e in es]; seetot+=sum(e['nsee'] for e in es); moretot+=sum(e.get('hasmore',0) for e in es)
    chunks=[];cur=[]
    for h in items:
        if cur and len(('\n'.join(cur+[h])).encode())>29000: chunks.append(cur); cur=[]
        cur.append(h)
    if cur: chunks.append(cur)
    jobs=[]
    for c in chunks:
        txt='\n'.join(c); first=re.match(r'<article class="ma-lex-item" id="([^"]+)"',txt).group(1)
        jobs.append(dict(kind='chunk',find=MK,replace=txt+'\n'+MK,delta=len(txt.encode())+1,dupcheck='id="%s"'%first,n=len(c)))
    nb=0;nl=0;skipped=[]
    if os.path.exists('en/%s.html'%L):
        page=open('en/%s.html'%L).read()
        final=page.replace(MK,''.join(j['replace'][:-len(MK)] for j in jobs)+MK) if jobs else page
        P=final
        for a in re.finditer(r'<article class="ma-lex-item" id="([^"]+)" data-a="[^"]+">(.*?)</article>',page,re.S):
            sl=a.group(1); key=(L,sl)
            if key not in want: continue
            body=a.group(0)
            have=set(re.findall(r'href="/en/medical-encyclopedia/[a-z0]/#([^"]+)"',body))
            add=[t for t in want[key] if t[1] not in have and t[1]!=sl]
            if not add: continue
            links=', '.join('<a href="%s%s/#%s">%s</a>'%(BASE,tl,ts,html.escape(names[ts],False)) for tl,ts in add)
            if '<p class="ma-lex-see">' in body:
                sp=body.index('<p class="ma-lex-see">'); end=body.index('</p>',sp); pos=a.start()+end; ins=', '+links
            else:
                end=body.index('</p>')+4; pos=a.start()+end; ins='<p class="ma-lex-see">See also: '+links+'</p>'
            st=max(a.start(),pos-70); f=page[st:pos]
            while P.count(f)!=1 and st>a.start(): st=max(a.start(),st-40); f=page[st:pos]
            if P.count(f)!=1 or '[REDACTED]' in f or '[REDACTED]' in ins: skipped.append(sl); continue
            P=P.replace(f,f+ins)
            jobs.append(dict(kind='see',find=f,replace=f+ins,delta=len(ins.encode()),dupcheck=None,n=len(add)))
            nb+=1; nl+=len(add)
        # simulate
        p=page
        for j in jobs:
            assert p.count(j['find'])==1,(L,j['find'][:60]); p=p.replace(j['find'],j['replace'])
        assert p==P
        open('en_final_%s.html'%L,'w').write(p)
    if jobs:
        json.dump(dict(page_id=IDS[L],letter=L,jobs=jobs),open('jobs/%s.json'%L,'w'),ensure_ascii=False)
    stats[L]=(len(es),len(chunks),nb,nl,len(skipped))
for k,v in stats.items(): print(k,v)
print('new see links',seetot,'more',moretot,'backfill entries',sum(v[2] for v in stats.values()),'links',sum(v[3] for v in stats.values()))
# index
idx=[[e['name'],e['a'],e['L'],e['slug'],e['den']] for e in sorted(new.values(),key=lambda e:e['slug'])]
blocks=[idx[i:i+250] for i in range(0,len(idx),250)]
ij=[]
for b in blocks:
    js=json.dumps(b,ensure_ascii=False,separators=(',',':')); assert '</' not in js and '\\' not in js
    t='<script type="application/json" class="ma-lex-idx">'+js+'</script>'
    ij.append(dict(kind='idx',find='<!--MA-LEX-IDX-->',replace=t+'\n<!--MA-LEX-IDX-->',delta=len(t.encode())+1,dupcheck='"%s"'%b[0][3],n=len(b)))
json.dump(dict(page_id=5568,letter='portal',jobs=ij),open('jobs/portal.json','w'),ensure_ascii=False)
print('idx blocks',len(ij),[j['delta'] for j in ij])
# ===== show.py
import json,sys
d=json.load(open('/home/claude/w/jobs/%s.json'%sys.argv[1]))
if len(sys.argv)==2:
    print('page_id',d['page_id'],'jobs',len(d['jobs']),'total_delta',sum(j['delta'] for j in d['jobs']))
    print(' '.join('%d:%s:%d'%(i,j['kind'],j['delta']) for i,j in enumerate(d['jobs'])))
else:
    for i in sys.argv[2].split(','):
        j=d['jobs'][int(i)]
        print('=== JOB %s  kind=%s  delta=%d  page_id=%d'%(i,j['kind'],j['delta'],d['page_id']))
        if j['dupcheck']: print('DUPCHECK<<<'+j['dupcheck']+'>>>')
        print('FIND<<<'+j['find']+'>>>')
        print('REPLACE<<<'+j['replace']+'>>>')
