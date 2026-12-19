# Lauf 05.11.2026 (4) R/S: Ablauf wie run_pq.py (build.py/want.py/jobs.py/show.py), dazu merge.py
# Neu: 15 Übersetzungsbatches; parse.py (DE-Artikel); merge.py fasst See-also-Ops auf einer Seite zusammen,
# wenn die Einfügestellen innerhalb von SPAN Bytes liegen (SPAN 2000: 1827 Backfill-Einfügungen -> ~1036 Ops).
# ===== parse.py
import re,html
def parse(c):
    out=[]
    for m in re.finditer(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]+)"><h2>(.*?)</h2><p>(.*?)</p>(.*?)</article>',c,re.S):
        s,a,n,t,rest=m.groups()
        see=re.findall(r'href="/medizin-lexikon/[a-z0]/#([^"]+)"',rest)
        mo=re.search(r'class="ma-lex-more"><a href="([^"]+)"',rest)
        out.append(dict(s=s,a=a,n=html.unescape(n),t=html.unescape(t),see=see,more=mo.group(1) if mo else None))
    return out
# ===== build.py
import json,html,collections,sys
sys.path.insert(0,'.')
from en_common import slug, letter, BASE
src={x['s']:x for x in json.load(open('src_all.json'))}
m=json.load(open('map_raw.txt')); idx=json.load(open('idx.json'))
FIX={'basic-reproduction-number':'Basic reproduction number','basic-psychosomatic-care-germany':'Basic psychosomatic care (Germany)'}
names={e[3]:FIX.get(e[3],e[0]) for e in idx}; exist={e[3]:e[2] for e in idx}
tr={}
for i in range(15):
    s_rows=[l.split('\t')[0] for l in open('tr/src_%02d.tsv'%i).read().splitlines()]
    t_rows=[l.split('\t') for l in open('tr/tr_%02d.tsv'%i).read().splitlines() if l.strip()]
    assert [r[0] for r in t_rows]==s_rows,(i)
    for s,n,x in t_rows: tr[s]=(n.strip(),x.strip())
errs=[];new={};alias={};newmap=dict(m)
for s,(n,x) in tr.items():
    es=slug(n); L=letter(n)
    if L=='0' or '"' in n or '\\' in n+x or len(x)<40 or '<' in n+x or '>' in n+x or 'REDACTED' in n+x: errs.append((s,n,x[:40]))
    if es in exist: alias[s]=(exist[es],es); newmap[s]=[exist[es],es]; continue
    if es in new: alias[s]=(new[es]['L'],es); newmap[s]=[new[es]['L'],es]; continue
    new[es]=dict(de=s,name=n,slug=es,L=L,a=src[s]['a'],text=x,see=src[s]['see'],more=src[s]['more'],den=src[s]['n'])
    newmap[s]=[L,es]; names[es]=n
MORE={"/medizin-lexikon/sodbrennen-reflux/":("Heartburn and Reflux Disease","/en/heartburn-and-reflux-disease-causes-and-help/"),
"/medizin-lexikon/nasenkorrektur/":("Nose Reshaping (Rhinoplasty)","/en/nose-reshaping-rhinoplasty-procedure-and-risks/"),
"/medizin-lexikon/rosazea/":("Rosacea","/en/rosacea-symptoms-triggers-and-treatment/"),
"/medizin-lexikon/reizdarmsyndrom/":("Irritable Bowel Syndrome","/en/irritable-bowel-syndrome-symptoms-diagnosis-and-treatment/"),
"/medizin-lexikon/rueckenschmerzen/":("Back Pain","/en/back-pain-causes-warning-signs-and-what-helps/"),
"/medizin-lexikon/schlaganfall/":("Stroke","/en/stroke-warning-signs-acute-treatment-and-prevention/"),
"/medizin-lexikon/nasennebenhoehlenentzuendung/":("Sinusitis","/en/sinusitis-symptoms-and-treatment/")}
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
    print('tr',len(tr),'new',len(new),'alias',len(alias)); print('errs',errs[:30])
    for s,v in alias.items(): print('ALIAS',s,'->',v, tr[s][0])
    print(collections.Counter(e['L'] for e in new.values()))
# ===== want.py
import json,collections,sys
sys.path.insert(0,'.')
from parse import parse
from build import newmap,new,m
de={}
for L in 'abcdefghiklmnoprs':
    for x in parse(json.load(open('de_%s.json'%L))['content']): de[x['s']]=x['see']
newslugs=set(new)
want=collections.defaultdict(list)
for s,see in de.items():
    if s not in m: continue
    key=tuple(m[s])
    if key[1] in newslugs: continue
    for t in see:
        if t in newmap and tuple(newmap[t])!=key and tuple(newmap[t]) not in want[key]:
            want[key].append(tuple(newmap[t]))
# ===== merge.py (nach jobs.py; Aufruf: python3 merge.py 2000)
import json,os,sys
SPAN=int(sys.argv[1]) if len(sys.argv)>1 else 4000
tot=0
for fn in sorted(os.listdir('jobs')):
    if fn=="portal.json": continue
    d=json.load(open("jobs/"+fn)); L=d['letter']
    if not os.path.exists('en/%s.html'%L): tot+=len(d['jobs']); continue
    page=open('en/%s.html'%L).read()
    chunks=[j for j in d['jobs'] if j['kind']=='chunk']; sees=[j for j in d['jobs'] if j['kind']=='see']
    pts=[]
    for j in sees:
        st=page.index(j['find']); assert page.count(j['find'])==1
        pts.append((st,st+len(j['find']),j['replace'][len(j['find']):]))
    pts.sort()
    cl=[]
    for p in pts:
        if cl and p[1]-cl[-1][0][0]<=SPAN: cl[-1].append(p)
        else: cl.append([p])
    # final page with chunks for uniqueness
    MK='<!--MA-LEX-ADD-->'
    newj=[]
    for c in cl:
        a=c[0][0]; b=c[-1][1]; fs=page[a:b]; r=''; cur=a
        for st,en,ins in c: r+=page[cur:en]+ins; cur=en
        newj.append(dict(kind="see",find=fs,replace=r,delta=len(r.encode())-len(fs.encode()),dupcheck=None,n=len(c)))
    # simulate
    p=page
    for j in chunks+newj:
        assert p.count(j['find'])==1,(L,j['find'][:80]); assert '[REDACTED]' not in j['find']
        p=p.replace(j['find'],j['replace'])
    assert p==open('en_final_%s.html'%L).read(),L
    d['jobs']=chunks+newj; json.dump(d,open("jobs/"+fn,"w"),ensure_ascii=False)
    print(L,len(sees),'->',len(newj),'maxfind',max([len(j['find']) for j in newj] or [0]))
    tot+=len(d['jobs'])
print('total ops',tot)
# ===== jobs.py, show.py: unverändert wie in run_pq.py (jobs.py: range(15) statt 12 nur in build.py)
