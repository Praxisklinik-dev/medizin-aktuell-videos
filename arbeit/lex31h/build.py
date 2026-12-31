import sys,json
from lib import *
def build(c,arts_,idxs,adds,out):
    ms=[arts_[i] for i in idxs]
    st=ms[0].start(4); en=ms[-1].end(4)
    find=c[st:en]
    rep=[];pos=st
    for m in ms:
        rep.append(c[pos:m.start(4)])
        o=m.group(4); s=m.group(1)
        if s in adds:
            a=adds[s]; assert '\\' not in a and '<' not in a and '>' not in a, s
            rep.append(o+' '+a)
        else: rep.append(o)
        pos=m.end(4)
    replace=''.join(rep)
    assert c.count(find)==1
    nc=c.replace(find,replace)
    A1=arts(c);A2=arts(nc)
    assert len(A1)==len(A2)
    for x,y in zip(A1,A2):
        assert x.group(1)==y.group(1) and x.group(2)==y.group(2) and x.group(5)==y.group(5) and x.group(3)==y.group(3)
        assert y.group(4).startswith(x.group(4))
    assert nc.count('<article')==c.count('<article') and nc.count('</article>')==c.count('</article>')
    assert nc.count('<p')==c.count('<p') and nc.count('</p>')==c.count('</p>')
    for s in adds: 
        i=[m.group(1) for m in A2].index(s); w=wc(A2[i].group(4))
        print(s,w)
    json.dump({'find':find,'replace':replace},open(out,'w'),ensure_ascii=False)
    print(out,len(find),len(replace)-len(find))
    return nc
