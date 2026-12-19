import json,re,html,collections,os
from parse import parse
from de_j_min import J
nm=json.load(open('newmap.json')); m=json.load(open('map_raw.txt')); idx=json.load(open('idx.json')); ens=json.load(open('ens.json'))
names={e[3]:e[0] for e in idx}
for e in ens.values(): names[e['slug']]=e['name']
de={}
for L in 'abcdefghiklm':
    for x in parse(json.load(open('de_'+L+'.json'))['content']): de[x['s']]=x['see']
for s,v in J.items(): de[s]=v
want=collections.defaultdict(list)  # (L,slug) -> [(L,s)]
for s,see in de.items():
    if s not in m: continue
    key=tuple(m[s])
    for t in see:
        if t in nm and tuple(nm[t])!=key and tuple(nm[t]) not in want[key]: want[key].append(tuple(nm[t]))
BASE='/en/medical-encyclopedia/'
os.makedirs('ops',exist_ok=True)
tot=collections.Counter(); skipped=[]
for L in 'abcdefghilm':
    page=open('en/%s.html'%L).read()
    chunk=''.join(open('out/'+f).read() for f in sorted(os.listdir('out')) if f.startswith(L+'_'))
    final=page+chunk
    ops=[];P=[final]
    for a in re.finditer(r'<article class="ma-lex-item" id="([^"]+)" data-a="[^"]+">(.*?)</article>',page,re.S):
        sl=a.group(1); key=(L,sl)
        if key not in want: continue
        body=a.group(0)
        have=set(re.findall(r'href="/en/medical-encyclopedia/[a-z]/#([^"]+)"',body))
        add=[t for t in want[key] if t[1] not in have and t[1]!=sl]
        if not add: continue
        links=', '.join('<a href="%s%s/#%s">%s</a>'%(BASE,tl,ts,html.escape(names[ts],False)) for tl,ts in add)
        if '<p class="ma-lex-see">' in body:
            sp=body.index('<p class="ma-lex-see">'); end=body.index('</p>',sp)
            pos=a.start()+end; ins=', '+links
        else:
            end=body.index('</p>')+4; pos=a.start()+end; ins='<p class="ma-lex-see">See also: '+links+'</p>'
        # find: back from pos, at least 60 chars, within article
        st=max(a.start(),pos-70); f=page[st:pos]
        def ok(f): return P[0].count(f)==1 and all(P[0].count(o['find'])<=1 for o in ops)
        while P[0].count(f)!=1 and st>a.start(): st=max(a.start(),st-40); f=page[st:pos]
        if P[0].count(f)!=1 or '[REDACTED]' in f or '[REDACTED]' in ins:
            skipped.append((L,sl)); continue
        P[0]=P[0].replace(f,f+ins)
        ops.append(dict(find=f,replace=f+ins,delta=len(ins.encode()),n=len(add)))
    p=final
    for o in ops:
        assert p.count(o['find'])==1,(L,o['find']); p=p.replace(o['find'],o['replace'])
    json.dump(ops,open('ops/%s.json'%L,'w'),ensure_ascii=False)
    tot[L]=(len(ops),sum(o['n'] for o in ops))
print(tot, 'skipped',skipped)
print(sum(v[0] for v in tot.values()), sum(v[1] for v in tot.values()))
# small pages need
sm=collections.Counter(k[0] for k in want if k[0] not in 'abcdefghilm')
print('small pages want (entries, unchecked):',sm)
