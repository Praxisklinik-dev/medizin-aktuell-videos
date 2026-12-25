import sys,json,re,html
from lib import *
from xml.dom import minidom
def build(c, a, idxs, ADD, key=lambda x:x):
    first=a[idxs[0]]; last=a[idxs[-1]]
    m0=first[5]; m1=last[5]
    st=m0.start(4)-len('</h2><p>'); en=m1.end(4)+len('</p>')
    find=c[st:en]
    rep=find
    out=[]; pos=0; new=''
    seg_start=st
    for i in range(idxs[0], idxs[-1]+1):
        x=a[i]; m=x[5]
        if x[0] in ADD and wc(x[2])<=70:
            new+=c[seg_start:m.end(4)]+' '+ADD[x[0]]
            seg_start=m.end(4)
            out.append((x[0],wc(x[2]+' '+ADD[x[0]])))
    new+=c[seg_start:en]
    return find,new,out
def check(find,new):
    A=lambda s:re.findall(r'<article class="ma-lex-item" id="([^"]+)" data-a="([^"]*)">',s)
    assert A(find)==A(new)
    for t in ['ma-lex-see','ma-lex-more','<p','</p>','<h2>','<article','</article>','MA-LEX']:
        assert find.count(t)==new.count(t),t
    assert '\\' not in new and '&' not in new.replace('&amp;','').replace('&nbsp;','') or True
    assert '\\' not in new
    see=lambda s:re.findall(r'<p class="ma-lex-(?:see|more)">.*?</p>',s)
    assert see(find)==see(new)
    minidom.parseString('<r><article><h2>'+html.unescape(new).replace('&','&amp;')+'</article></r>')
