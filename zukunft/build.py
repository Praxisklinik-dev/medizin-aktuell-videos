# Zukunft der Medizin – Renderer (Stand 31.12.2026, Folge 8: Titel-/Kartenlänge per TITLE_S/CARD_S)
# Änderungen gegenüber Projektkopie medizin-aktuell/zukunft-der-medizin/build.py:
#  - Grafiken je Folge in gfxN.py (gN(key,c,step)); build.py lädt gfx<EP-Nr> und gfx2 automatisch.
#  - Grafiken von Folge 1 stehen weiter in der Projektkopie von build.py.
#  - Stimme v5: tts() lädt fertige WAV-Dateien (24 kHz) aus VO (Standard: ./vo), 0,42 s Stille, keine Schnitte, keine Zeitdehnung.
import sys,os,json,wave,math,importlib,html
import numpy as np
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
ep=importlib.import_module(sys.argv[1] if len(sys.argv)>1 else 'episode7')
EP,S=ep.EP,ep.S
OUT=os.path.join(D,'out_%d'%EP['nr']); os.makedirs(OUT,exist_ok=True)
VO=os.environ.get('VO',os.path.join(D,'vo'))
GAP=0.42
RC={0:'#3FC1C9',1:'#9B8CFF',2:'#FF8A65',3:'#4ADE9A',4:'#F6C343'}
RN={1:'Gentherapie',2:'KI gegen Krebs',3:'Longevity',4:'Lebensqualität'}
SR=24000
def tts(k,si):
    path=os.path.join(VO,f'p{k:02d}_{si}.wav')
    with wave.open(path) as w:
        assert w.getframerate()==SR and w.getnchannels()==1, path
        return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
GF=[]
for name,fn in ((f"gfx{EP['nr']}",f"g{EP['nr']}"),('gfx2','g2')):
    try: GF.append(getattr(importlib.import_module(name),fn))
    except (ImportError,AttributeError): pass
def g(key,c,step):
    for f in GF:
        r=f(key,c,step)
        if r: return r
    return '<svg viewBox="0 0 760 620"></svg>'
CSS='''*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;overflow:hidden;font-family:Inter,sans-serif;background:#071225;color:#E8F1FA}
.bg{position:absolute;inset:0;background:radial-gradient(1200px 700px at 85% 10%,rgba(63,193,201,.16),transparent 60%),radial-gradient(900px 600px at 0% 100%,rgba(155,140,255,.12),transparent 60%),#071225}
.top{position:absolute;left:90px;right:90px;top:60px;display:flex;justify-content:space-between;align-items:center}
.brand{font-size:24px;letter-spacing:.32em;font-weight:600;color:#9FB3CC}.brand b{color:#E8F1FA}
.chip{font-size:24px;font-weight:600;padding:10px 24px;border-radius:40px;border:2px solid}
.left{position:absolute;left:90px;top:200px;width:880px}.h{font-size:66px;font-weight:700;line-height:1.08;letter-spacing:-.01em}
.k{font-size:24px;letter-spacing:.3em;font-weight:600;margin-bottom:18px}
ul{list-style:none;margin-top:44px}li{font-size:36px;line-height:1.3;margin:0 0 26px;padding-left:44px;position:relative;color:#D5E2F0}li:before{content:"";position:absolute;left:0;top:15px;width:18px;height:18px;border-radius:50%}
li.off{opacity:0}
.panel{position:absolute;right:90px;top:190px;width:800px;height:640px;border-radius:28px;background:rgba(20,34,58,.75);border:1px solid #22344F;display:flex;align-items:center;justify-content:center}.panel svg{width:760px;height:620px;font-family:Inter}
.cap{position:absolute;left:90px;right:90px;bottom:56px;padding:22px 34px;border-radius:18px;background:rgba(3,8,18,.82);font-size:38px;line-height:1.3;font-weight:500;text-align:center}
.card{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding-left:160px}.num{font-size:260px;font-weight:800;line-height:.9;opacity:.9}.ct{font-size:110px;font-weight:800;letter-spacing:-.02em}.cs{font-size:46px;margin-top:24px;color:#C9D7E8}
.tiles{position:absolute;left:90px;right:90px;top:330px;display:grid;grid-template-columns:repeat(4,1fr);gap:28px}.tile{height:330px;border-radius:26px;padding:34px;background:rgba(20,34,58,.8);border-top:10px solid}.tile .n{font-size:90px;font-weight:800}.tile .t{font-size:38px;font-weight:700;margin-top:20px;line-height:1.15}
'''
def page(s,si,ns):
    rub=s['rub']; c=RC[rub]
    top=f'<div class="top"><div class="brand"><b>ZUKUNFT DER MEDIZIN</b> · FOLGE {EP["nr"]} · {EP["kw"]}</div>'+(f'<div class="chip" style="color:{c};border-color:{c}">{rub} · {RN[rub]}</div>' if rub else '')+'</div>'
    cap=s['sents'][si][1] if si>=0 else ''
    capd=f'<div class="cap">{html.escape(cap)}</div>' if cap else ''
    L=s['lay']
    if L=='title':
        helix=''.join(f'<circle cx="{960+math.sin(i*0.5)*220}" cy="{120+i*24}" r="9" fill="#3FC1C9" opacity=".8"/><circle cx="{960-math.sin(i*0.5)*220}" cy="{120+i*24}" r="9" fill="#9B8CFF" opacity=".8"/>' for i in range(36))
        return f'<svg style="position:absolute;left:0;top:0;opacity:.35" width="1920" height="1080">{helix}</svg><div class="card" style="align-items:center;padding:0;text-align:center"><div class="k" style="color:#3FC1C9;font-size:30px">DAS WOCHENMAGAZIN VON MEDIZIN-AKTUELL.EU</div><div class="ct" style="font-size:150px">Zukunft der Medizin</div><div class="cs">Folge {EP["nr"]} · {EP["kw"]}</div></div>'
    if L=='card':
        return top+f'<div class="card" style="background:linear-gradient(90deg,{c}33,transparent 70%)"><div class="num" style="color:{c}">{rub}</div><div class="ct">{html.escape(s["head"])}</div><div class="cs">{html.escape(s["sub"])}</div></div>'
    if L=='overview':
        tiles=''.join(f'<div class="tile" style="border-color:{RC[i+1]}"><div class="n" style="color:{RC[i+1]}">{i+1}</div><div class="t">{html.escape(t)}</div></div>' for i,t in enumerate(s['facts']))
        return top+f'<div class="left" style="top:190px"><div class="h">{s["head"]}</div></div><div class="tiles">{tiles}</div>'+capd
    if L=='outro':
        return f'<div class="card" style="align-items:center;padding:0;text-align:center"><div class="ct">Bis nächste Woche</div><div class="cs" style="color:#3FC1C9;font-size:60px;margin-top:40px">medizin-aktuell.eu</div><div class="cs" style="font-size:28px;margin-top:60px;color:#8FA3BF">Alle Quellen im Beitrag · Keine Anlageberatung · Ersetzt keine ärztliche Beratung</div><div class="cs" style="font-size:28px;margin-top:14px;color:#8FA3BF">Grafiken und Musik mit digitaler Unterstützung · Stimme: KI-Nachbildung von Dr. Görkem Atalay, autorisiert.</div></div>'+capd
    nfa=len(s['facts']); shown=min(nfa,max(1,round((si+1)*nfa/ns))) if ns else nfa
    lis=''.join(f'<li class="{"" if i<shown else "off"}"><span style="position:absolute;left:0;top:15px;width:18px;height:18px;border-radius:50%;background:{c}"></span>{html.escape(f)}</li>' for i,f in enumerate(s['facts']))
    kick='IM PORTRÄT' if L=='portrait' else 'NEU'
    if rub==4 and L=='split': kick='IM FOKUS'
    return top+f'<div class="left"><div class="k" style="color:{c}">{kick}</div><div class="h">{html.escape(s["head"])}</div><ul>{lis}</ul></div><div class="panel">{g(s["gfx"],c,si)}</div>'+capd
states=[]; audio=[]; pad=lambda t: np.zeros(int(SR*t),np.float32)
for k,s in enumerate(S):
    for si,(sp,cap) in enumerate(s['sents']):
        if s['lay']=='title': a=pad(float(os.environ.get('TITLE_S','3.6')))
        elif s['lay']=='card': a=pad(float(os.environ.get('CARD_S','2.4')))
        elif os.environ.get('NOAUDIO')=='1': a=pad(4.0)
        else: a=np.concatenate([tts(k,si),pad(GAP)])
        audio.append(a); states.append((k,si,len(a)/SR))
voice=np.concatenate(audio); T=len(voice)/SR
if os.environ.get('NOFRAMES')!='1':
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']); pg=b.new_page(viewport={'width':1920,'height':1080})
    for n,(k,si,d) in enumerate(states):
        s=S[k]; pg.set_content(f'<html><head><style>{CSS}</style></head><body><div class="bg"></div>{page(s,si,len(s["sents"]))}</body></html>'); pg.wait_for_timeout(60)
        pg.screenshot(path=os.path.join(OUT,f'f_{n:03d}.jpg'),type='jpeg',quality=92)
    b.close()
t=np.arange(int(SR*(T+1)))/SR; mus=np.zeros_like(t)
ch=[[220,261.63,329.63],[174.61,220,261.63],[196,246.94,293.66],[164.81,196,246.94]]
for i,f in enumerate(ch*int(T/32+2)):
    st=i*8.0
    if st>T+1: break
    m=(t>=st)&(t<st+9.5); tt=t[m]-st; env=np.minimum(1,tt/2.5)*np.minimum(1,np.maximum(0,(9.5-tt)/2.5))
    for fr in f:
        mus[m]+=env*(np.sin(2*np.pi*fr*tt)+.35*np.sin(2*np.pi*fr*2*tt)+.12*np.sin(2*np.pi*fr*3*tt))*(1+.15*np.sin(2*np.pi*.2*tt))
mus=mus/np.abs(mus).max()*0.07; mus*=np.minimum(1,t/3)*np.minimum(1,np.maximum(0,(T+1-t)/3))
v=np.zeros_like(t); v[:len(voice)]=voice/max(np.abs(voice).max(),1e-6)*0.85
mix=np.clip(v+mus,-1,1)
with wave.open(os.path.join(OUT,'mix.wav'),'w') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
with open(os.path.join(OUT,'list.txt'),'w') as f:
    for n,(k,si,d) in enumerate(states): f.write(f"file 'f_{n:03d}.jpg'\nduration {d:.3f}\n")
    f.write(f"file 'f_{len(states)-1:03d}.jpg'\n")
json.dump({'states':states,'T':T},open(os.path.join(OUT,'timing.json'),'w'))
print('states',len(states),'T',round(T,1))
