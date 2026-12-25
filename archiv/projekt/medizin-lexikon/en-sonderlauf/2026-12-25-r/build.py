import json,re,sys
sys.path.insert(0,'.')
from en_r_add_0615 import ADD
c=json.load(open(sys.argv[1]))['content']
arts=list(re.finditer(r'<article[^>]*id="([^"]+)"[^>]*>(.*?)</article>',c,re.S))
idx={m.group(1):i for i,m in enumerate(arts)}
def wc(t): return len(re.sub('<[^>]+>','',t).split())
out={}
for name,ids in [('A',list(range(104,125))),('B',[284,285,286,288,289,290,292,294,295,296]+list(range(298,310)))]:
    slugs=[arts[i].group(1) for i in ids]
    lo=arts[ids[0]].start(); hi=arts[ids[-1]].end()
    seg=c[lo:hi]; new=seg
    for s in slugs:
        a=arts[idx[s]].group(0)
        m=re.search(r'(</h2>)<p>(.*?)</p>',a,re.S)
        orig=m.group(2); assert wc(orig)<=70
        add=ADD[s]; tot=wc(orig)+wc(add)
        assert 80<=tot<=150,(s,tot)
        na=a[:m.start()]+'</h2><p>'+orig+' '+add+'</p>'+a[m.end():]
        assert new.count(a)==1; new=new.replace(a,na)
    # trim common prefix/suffix to first target <h2> .. last target </p>
    fs=seg.index('<h2>'); 
    # suffix: after last target's first </p>
    lastart=arts[ids[-1]].group(0); m=re.search(r'</h2><p>.*?</p>',lastart,re.S)
    tail=len(lastart)-m.end()
    find=seg[fs:len(seg)-tail]; rep=new[fs:len(new)-tail]
    assert c.count(find)==1 and '\\' not in rep
    # checks
    for pat in [r'<article',r'id="[^"]+"',r'data-a="[^"]+"',r'<p class="ma-lex-see">.*?</p>',r'<p class="ma-lex-more">.*?</p>',r'<h2>']:
        assert re.findall(pat,find,re.S)==re.findall(pat,rep,re.S),pat
    assert rep.count('<p')==rep.count('</p>') and find.count('<p')==find.count('</p>')
    print(name,len(slugs),'find',len(find.encode()),'delta',len(rep.encode())-len(find.encode()))
    out[name]={'find':find,'replace':rep,'delta':len(rep.encode())-len(find.encode())}
json.dump(out,open('blocks.json','w'))
print('total',len(c.encode()))
