# Schematische Grafiken für Folge 7 (keine Messwerte außer den im Beitrag genannten Zahlen)
import math
W='#E8F1FA'; M='#8FA3BF'; WARN='#FFB4A2'
def svg(s): return f'<svg viewBox="0 0 760 620">{s}</svg>'
def note(t,y=585,col=M,size=24): return f'<text x="380" y="{y}" text-anchor="middle" font-size="{size}" fill="{col}">{t}</text>'
def brain(x,y,c,sc=1):
    return f'<g transform="translate({x},{y}) scale({sc})"><ellipse rx="150" ry="115" fill="#2A2F4F" stroke="{c}" stroke-width="4"/><path d="M-100,-20 Q-60,-80 -10,-40 Q40,-95 100,-20 M-90,40 Q-30,0 20,40 Q70,10 110,40" fill="none" stroke="{c}" stroke-width="4" opacity=".7"/></g>'
def g7(key,c,step):
    if key=='shank3':
        dna=''.join(f'<rect x="{70+i*30}" y="150" width="22" height="44" rx="5" fill="{"#FF6B6B" if i in (9,10) and step<1 else ("#3A4E6E" if i not in (9,10) else c)}"/>' for i in range(21))
        s=f'<text x="70" y="125" font-size="26" fill="{M}">Gen SHANK3 (Abschnitt)</text>{dna}'
        s+=f'<text x="380" y="240" text-anchor="middle" font-size="24" fill="{"#FF6B6B" if step<1 else c}">{"verändert" if step<1 else "intakte Kopie"}</text>'
        if step>=1:
            s+=f'<g transform="translate(150,400)"><circle r="46" fill="none" stroke="{c}" stroke-width="5"/><circle r="14" fill="{c}"/><text y="90" text-anchor="middle" font-size="22" fill="{M}">Gen-Fähre</text></g><path d="M215,400 L330,400" stroke="{c}" stroke-width="5"/>'+brain(520,400,c,.85)
        return svg(s+note('Grafik schematisch'))
    if key=='brainnet':
        pts=[(220,200),(330,150),(450,170),(540,240),(260,330),(400,300),(510,360),(330,430)]
        ed=[(0,1),(1,2),(2,3),(0,4),(4,5),(5,6),(3,6),(5,7),(1,5),(2,5),(4,7)]
        on=ed if step>=0 else ed[:4]
        s=brain(380,290,c,2.2).replace('fill="#2A2F4F"','fill="#1B2440"')
        s+=''.join(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{c}" stroke-width="4" opacity=".85"/>' for a,b in on)
        s+=''.join(f'<circle cx="{x}" cy="{y}" r="12" fill="{W}"/>' for x,y in pts)
        if step>=1: s+=f'<rect x="120" y="505" width="520" height="56" rx="28" fill="none" stroke="{WARN}" stroke-width="3"/><text x="380" y="542" text-anchor="middle" font-size="24" fill="{WARN}">Schwierigste Denkaufgaben: kein Effekt</text>'
        return svg(s)
    if key=='timeline7':
        pts=[(140,'Labor','Tiermodelle'),(380,'2025','Tests am Menschen'),(620,'?','Ergebnisse')]
        s='<line x1="110" y1="290" x2="650" y2="290" stroke="#3A4E6E" stroke-width="6"/>'
        for i,(x,a,b) in enumerate(pts):
            col=c if i<2 else '#3A4E6E'
            s+=f'<circle cx="{x}" cy="290" r="26" fill="{col}"/><text x="{x}" y="230" text-anchor="middle" font-size="32" font-weight="700" fill="{W}">{a}</text><text x="{x}" y="360" text-anchor="middle" font-size="22" fill="{M}">{b}</text>'
        if step>=1: s+=f'<rect x="90" y="440" width="580" height="70" rx="35" fill="none" stroke="{WARN}" stroke-width="3"/><text x="380" y="484" text-anchor="middle" font-size="25" fill="{WARN}">Tierdaten nicht einfach übertragbar</text>'
        return svg(s)
    if key=='p_kriya':
        s=f'<g transform="translate(250,300)"><path d="M-60,-200 Q-110,0 -70,200 L30,200 Q60,0 40,-200Z" fill="#7B3F3F" opacity=".85"/><text x="-15" y="245" text-anchor="middle" font-size="22" fill="{M}">Muskel</text></g>'
        s+=f'<g transform="translate(470,170) rotate(35)"><rect x="-12" y="-90" width="24" height="150" rx="6" fill="none" stroke="{W}" stroke-width="4"/><line x1="0" y1="60" x2="0" y2="110" stroke="{W}" stroke-width="4"/></g>'
        if step>=1: s+=''.join(f'<circle cx="{230+(i%3)*30}" cy="{220+(i//3)*60}" r="11" fill="{c}"/>' for i in range(9))+f'<text x="520" y="330" font-size="26" fill="{c}">Enzym</text><text x="520" y="362" font-size="26" fill="{c}">Glukokinase</text>'
        if step>=2: s+=f'<text x="520" y="430" font-size="24" fill="{W}">Zucker aus dem Blut</text><text x="520" y="460" font-size="24" fill="{W}">aufnehmen</text>'
        return svg(s+note('Grafik schematisch'))
    if key=='neigh':
        cols=['#9B8CFF','#3FC1C9','#FF8A65','#4ADE9A','#F6C343','#E879F9']
        s=''
        import random; r=random.Random(7)
        cent=[(200,180),(380,140),(560,190),(250,380),(450,350),(600,420)]
        for ci,(cx,cy) in enumerate(cent):
            if ci>=3 and step<1: continue
            s+=f'<circle cx="{cx}" cy="{cy}" r="80" fill="{c}" opacity=".08" stroke="{c}" stroke-opacity=".5" stroke-width="2"/>'
            for k in range(9):
                a=r.random()*6.28; d=r.random()*60
                s+=f'<circle cx="{cx+math.cos(a)*d:.0f}" cy="{cy+math.sin(a)*d:.0f}" r="9" fill="{cols[r.randrange(6)]}"/>'
        return svg(s+note('Farbe = Organ · Gruppe = Erbgut-Ähnlichkeit · schematisch',size=22))
    if key=='her2':
        s=f'<g transform="translate(380,230)"><circle r="175" fill="none" stroke="{c}" stroke-width="10"/><text y="-10" text-anchor="middle" font-size="48" font-weight="700" fill="{W}">HER2</text><text y="36" text-anchor="middle" font-size="24" fill="{M}">Untergruppe bei Brustkrebs</text></g>'
        if step>=1: s+=f'<rect x="40" y="460" width="680" height="70" rx="35" fill="none" stroke="{WARN}" stroke-width="3"/><text x="380" y="504" text-anchor="middle" font-size="24" fill="{WARN}">Forschungswerkzeug · prospektive Prüfung nötig</text>'
        return svg(s)
    if key=='p_owkin':
        hs=[(150,170),(150,330),(150,490)]
        s=''.join(f'<g transform="translate({x},{y})"><rect x="-70" y="-50" width="140" height="100" rx="12" fill="#18263E" stroke="#3A4E6E" stroke-width="3"/><text y="8" text-anchor="middle" font-size="22" fill="{W}">Klinik {i+1}</text></g>' for i,(x,y) in enumerate(hs))
        s+=f'<g transform="translate(560,330)"><circle r="80" fill="{c}" opacity=".25" stroke="{c}" stroke-width="4"/><text y="10" text-anchor="middle" font-size="28" font-weight="700" fill="{W}">Modell</text></g>'
        if step>=1: s+=''.join(f'<path d="M225,{y} L475,330" stroke="{c}" stroke-width="3" stroke-dasharray="10 8"/>' for x,y in hs)+f'<text x="380" y="120" text-anchor="middle" font-size="22" fill="{c}">nur Modell-Updates, keine Patientendaten</text>'
        return svg(s+note('Föderiertes Lernen · schematisch'))
    if key=='lifeexp':
        s=f'<text x="60" y="80" font-size="26" fill="{M}">Lebenserwartung (Jahre)</text>'
        bars=[('weltweit 1950',49,'#6B7C99'),('weltweit heute',73,c),('Japan, Spanien',85,c)]
        for i,(lab,v,col) in enumerate(bars):
            y=120+i*120
            s+=f'<text x="60" y="{y+10}" font-size="24" fill="{M}">{lab}</text><rect x="60" y="{y+25}" width="{v*4.6:.0f}" height="54" rx="8" fill="{col}"/><text x="{75+v*4.6:.0f}" y="{y+63}" font-size="34" font-weight="700" fill="{W}">{"~" if i!=1 else "~"}{v}</text>'
        if step>=1: s+=f'<line x1="{60+122*4.6:.0f}" y1="110" x2="{60+122*4.6:.0f}" y2="480" stroke="{WARN}" stroke-width="4" stroke-dasharray="10 8"/><text x="{60+122*4.6:.0f}" y="510" text-anchor="middle" font-size="22" fill="{WARN}">Grenze ~120–125</text>'
        return svg(s)
    if key=='healthspan':
        items=['Gentest','Laborpaket','Wearable','Ganzkörper-Scan']
        s=''.join(f'<g transform="translate({190+(i%2)*380},{150+(i//2)*170})"><rect x="-150" y="-55" width="300" height="110" rx="18" fill="#18263E" stroke="{c}" stroke-width="3"/><text y="10" text-anchor="middle" font-size="28" fill="{W}">{t}</text></g>' for i,t in enumerate(items))
        if step>=1: s+=f'<rect x="90" y="450" width="580" height="70" rx="35" fill="none" stroke="{WARN}" stroke-width="3"/><text x="380" y="494" text-anchor="middle" font-size="25" fill="{WARN}">Fehlalarme, unnötige Folgeuntersuchungen</text>'
        return svg(s)
    if key=='p_aspen':
        st=[('Hautzelle','#6B7C99'),('Stammzelle',c),('Dopamin-Vorläufer',c)]
        s=''
        for i,(t,col) in enumerate(st):
            if i>step+1: continue
            x=130+i*250
            s+=f'<g transform="translate({x},220)"><circle r="62" fill="{col}" opacity=".35" stroke="{col}" stroke-width="4"/><circle r="20" fill="{col}"/><text y="105" text-anchor="middle" font-size="22" fill="{W}">{t}</text></g>'
            if i<2 and i<step+1: s+=f'<path d="M{x+75},220 L{x+170},220" stroke="{M}" stroke-width="5"/>'
        if step>=1: s+=brain(380,450,c,.7)+f'<text x="600" y="460" text-anchor="middle" font-size="22" fill="{M}">Einsetzen ins Gehirn</text>'
        return svg(s+note('Grafik schematisch',y=600,size=20))
    if key=='spine':
        s=''.join(f'<rect x="340" y="{70+i*58}" width="80" height="44" rx="10" fill="#3A4E6E"/>' for i in range(8))
        s+=f'<line x1="380" y1="60" x2="380" y2="540" stroke="{W}" stroke-width="6" opacity=".6"/><rect x="345" y="250" width="70" height="20" fill="#FF6B6B"/><text x="470" y="266" font-size="24" fill="#FF6B6B">Verletzung</text>'
        s+=f'<rect x="395" y="340" width="40" height="130" rx="8" fill="{c}" opacity=".9"/><text x="460" y="410" font-size="24" fill="{c}">Stimulator</text>'
        if step>=1: s+=f'<text x="120" y="420" text-anchor="middle" font-size="60" font-weight="800" fill="{W}">47</text><text x="120" y="455" text-anchor="middle" font-size="22" fill="{M}">von 47 bewegten</text><text x="120" y="482" text-anchor="middle" font-size="22" fill="{M}">≥ 1 Gelenk</text>'
        return svg(s+note('Grafik schematisch'))
    if key=='joints':
        s=f'<g transform="translate(380,90)" stroke="{W}" stroke-width="10" stroke-linecap="round" fill="none"><path d="M-80,0 L80,0 M-60,0 L-80,200 L-70,400 M60,0 L80,200 L70,400 M-70,400 L-130,410 M70,400 L130,410"/></g>'
        for x,y in [(300,90),(460,90),(300,290),(460,290),(310,490),(450,490)]:
            s+=f'<circle cx="{x}" cy="{y}" r="22" fill="{c}" opacity=".9"/>'
        s+=f'<text x="600" y="200" text-anchor="middle" font-size="24" fill="{M}">6 Gelenke</text><text x="600" y="232" text-anchor="middle" font-size="24" fill="{M}">getestet</text>'
        if step>=1: s+=f'<rect x="60" y="540" width="640" height="56" rx="28" fill="none" stroke="{WARN}" stroke-width="3"/><text x="380" y="577" text-anchor="middle" font-size="23" fill="{WARN}">Gemessen im Liegen · Alltag offen</text>'
        return svg(s)
    if key=='p_onward':
        s=f'<g transform="translate(380,300)"><path d="M-70,-230 Q-90,0 -60,230 L60,230 Q90,0 70,-230Z" fill="#26344C"/>'+''.join(f'<rect x="-34" y="{-210+i*55}" width="68" height="36" rx="8" fill="#3A4E6E"/>' for i in range(8))
        s+=''.join(f'<rect x="{-130 if i%2 else 90}" y="{-60+(i//2)*70}" width="40" height="40" rx="8" fill="{c}"/>' for i in range(4))+'</g>'
        s+=f'<text x="380" y="40" text-anchor="middle" font-size="24" fill="{c}">Elektroden auf der Haut</text>'
        return svg(s+note('Stimulation von außen · Grafik schematisch'))
    return None
