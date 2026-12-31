# Schematische Grafiken für Folge 8 (keine Messwerte außer den im Beitrag genannten Zahlen)
W='#E8F1FA'; M='#8FA3BF'; WARN='#FFB4A2'
def svg(s): return f'<svg viewBox="0 0 760 620">{s}</svg>'
def note(t,y=585,col=M,size=24): return f'<text x="380" y="{y}" text-anchor="middle" font-size="{size}" fill="{col}">{t}</text>'
def t(x,y,s,size=26,col=W,anc='middle',w=400): return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="{size}" font-weight="{w}" fill="{col}">{s}</text>'
def bars(vals,labels,c,maxv,y0=470,h=300,x0=200,gap=240,fmt='{}'):
    s=f'<line x1="120" y1="{y0}" x2="660" y2="{y0}" stroke="#3A4E6E" stroke-width="4"/>'
    for i,(v,l) in enumerate(zip(vals,labels)):
        bh=h*v/maxv; x=x0+i*gap; col=c if i==0 else '#5B6E8C'
        s+=f'<rect x="{x}" y="{y0-bh}" width="130" height="{bh}" rx="10" fill="{col}"/>'+t(x+65,y0-bh-16,fmt.format(v),30,W,w=700)+t(x+65,y0+40,l,24,M)
    return s
def g8(key,c,step):
    if key=='islets':
        s=''
        for i in range(7):
            x=150+(i%4)*70+(i//4)*35; y=200+(i//4)*70
            s+=f'<circle cx="{x}" cy="{y}" r="30" fill="{c}" opacity=".85"/><circle cx="{x}" cy="{y}" r="9" fill="#071225"/>'
        s+=t(260,340,'Inselzellen (Labor)',24,M)
        # Abwehrzelle
        s+=f'<g transform="translate(560,240)"><circle r="54" fill="#5B6E8C"/><circle r="20" fill="#071225"/>'+''.join(f'<line x1="0" y1="0" x2="{70*__import__("math").cos(a/6*6.283):.0f}" y2="{70*__import__("math").sin(a/6*6.283):.0f}" stroke="#5B6E8C" stroke-width="6"/>' for a in range(6))+'</g>'+t(560,345,'Abwehrzelle',24,M)
        s+=f'<text x="410" y="250" font-size="54" fill="{WARN if step<1 else c}" text-anchor="middle">{"?" if step>=1 else "!"}</text>'
        if step>=1:
            s+=f'<rect x="120" y="420" width="520" height="70" rx="35" fill="none" stroke="{c}" stroke-width="3"/>'+t(380,465,'3 Gen-Änderungen + Notschalter',25,c)
        return svg(s+note('Grafik schematisch'))
    if key=='timeline8':
        pts=[(140,'1 Patient','Vorgänger UP421'),(380,'21.12.2026','Studie freigegeben'),(620,'?','Ergebnisse')]
        s='<line x1="110" y1="290" x2="650" y2="290" stroke="#3A4E6E" stroke-width="6"/>'
        for i,(x,a,b) in enumerate(pts):
            col=c if i<2 else '#3A4E6E'
            s+=f'<circle cx="{x}" cy="290" r="26" fill="{col}"/>'+t(x,230,a,28,W,w=700)+t(x,360,b,22,M)
        s+=f'<rect x="90" y="440" width="580" height="70" rx="35" fill="none" stroke="{WARN}" stroke-width="3"/>'+t(380,484,'Rund 12 Erwachsene, Phase 1/2',25,WARN)
        return svg(s)
    if key=='p_yoltech':
        s=f'<path d="M130,260 Q150,150 300,160 Q440,150 470,230 Q480,330 330,360 Q170,380 130,260Z" fill="#7B3F3F" opacity=".85"/>'+t(300,270,'Leber',28,W,w=700)
        s+=''.join(f'<circle cx="{560+(i%3)*40}" cy="{200+(i//3)*40}" r="14" fill="{c}" opacity=".9"/>' for i in range(6))+t(600,320,'Nanopartikel',22,M)
        if step>=1: s+=f'<rect x="150" y="420" width="460" height="60" rx="30" fill="none" stroke="{c}" stroke-width="3"/>'+t(380,460,'Gen abgeschaltet → weniger Oxalat',24,c)
        if step>=2: s+=t(380,525,'Zahlen: Unternehmensangaben',22,WARN)
        return svg(s+note('Grafik schematisch'))
    if key=='nsabp':
        s=''
        for i in range(10):
            for j in range(16):
                s+=f'<rect x="{130+j*32}" y="{110+i*32}" width="22" height="22" rx="4" fill="{c if (i*16+j)%5==0 else "#3A4E6E"}"/>'
        s+=t(380,470,'1.607 Frauen · im Mittel 14,2 Jahre beobachtet',24,M)
        if step>=1: s+=f'<rect x="130" y="500" width="500" height="56" rx="28" fill="none" stroke="{c}" stroke-width="3"/>'+t(380,537,'Hochrisiko: +12 Prozentpunkte nach 10 J.',23,c)
        return svg(s)
    if key=='retro':
        s=f'<path d="M560,200 A190,190 0 1,0 600,330" fill="none" stroke="{c}" stroke-width="10"/><polygon points="600,300 630,350 570,345" fill="{c}"/>'
        s+=t(380,300,'Rückblick',40,W,w=700)+t(380,345,'auf alte Studiendaten',26,M)
        s+=f'<rect x="120" y="500" width="520" height="56" rx="28" fill="none" stroke="{WARN}" stroke-width="3"/>'+t(380,537,'Prospektive Prüfung nötig',24,WARN)
        return svg(s)
    if key=='p_mayo':
        s=bars([73,39],['KI','Fachärzte'],c,100,fmt='≈{} %')
        s+=t(380,90,'Treffer auf früheren CT-Bildern',26,M)
        if step>=2: s+=t(380,560,'Fehlalarm: fast jede 5. gesunde Person',24,WARN)
        return svg(s)
    if key=='endo':
        orgs=['Leber','Niere','Herz','Lunge','Gehirn','Muskel','Fett','Darm']
        s=''
        for i,o in enumerate(orgs):
            x=150+(i%4)*155; y=190+(i//4)*170
            s+=f'<circle cx="{x}" cy="{y}" r="52" fill="none" stroke="{c}" stroke-width="5"/><path d="M{x-35},{y} Q{x},{y-35} {x+35},{y}" fill="none" stroke="{c}" stroke-width="4" opacity=".7"/>'+t(x,y+88,o,22,M)
        if step>=1: s+=t(380,560,'Ca. 1,3 Mio. Zellen · Mäuse 3–23 Monate',24,W)
        return svg(s+note('Organe schematisch, Auswahl',y=600,size=20))
    if key=='organs':
        s='<line x1="110" y1="470" x2="680" y2="470" stroke="#3A4E6E" stroke-width="4"/>'+t(395,515,'Alter (Monate) – Verlauf schematisch',22,M)
        rows=[('Leber',[(6,1)],190),('Niere',[(11,1)],290),('Herz',[(8,1),(18,1)],390)]
        for n,ev,y in rows:
            s+=t(150,y+8,n,24,W,'end')+f'<line x1="170" y1="{y}" x2="680" y2="{y}" stroke="#22344F" stroke-width="2"/>'
            for m,_ in ev: s+=f'<circle cx="{170+m*22}" cy="{y}" r="18" fill="{c}"/>'
        if step>=1: s+=f'<rect x="140" y="535" width="480" height="50" rx="25" fill="none" stroke="{WARN}" stroke-width="3"/>'+t(380,568,'Nur Mäuse · Bestätigung nötig',22,WARN)
        return svg(s)
    if key=='p_altos':
        s=f'<g transform="translate(250,280)"><circle r="110" fill="#3A4E6E"/><circle r="38" fill="#1B2440"/></g>'+t(250,440,'alte Zelle',24,M)
        s+=f'<path d="M390,280 L470,280" stroke="{c}" stroke-width="6"/><polygon points="470,265 495,280 470,295" fill="{c}"/>'
        s+=f'<g transform="translate(600,280)"><circle r="95" fill="{c}" opacity=".85"/><circle r="32" fill="#1B2440"/></g>'+t(600,440,'„jünger“ arbeitend',24,c)
        if step>=1: s+=t(380,500,'Zelltyp bleibt erhalten',26,W)
        if step>=1: s+=t(380,545,'Noch kein Wirkstoff in Studien am Menschen',23,WARN)
        return svg(s+note('Grafik schematisch'))
    if key=='link':
        s=f'<ellipse cx="380" cy="250" rx="220" ry="160" fill="#2A2F4F" stroke="{c}" stroke-width="4"/>'
        s+=''.join(f'<path d="M{300+i*12},120 q{(-1)**i*8},40 {(-1)**i*3},{60+i%4*12}" fill="none" stroke="{c}" stroke-width="2"/>' for i in range(14))
        s+=f'<rect x="300" y="100" width="160" height="28" rx="12" fill="{W}"/>'+t(380,470,'Implantat schematisch',22,M)
        if step>=1: s+=t(380,530,'Bis zu 20 Erwachsene mit ALS',26,c)
        return svg(s)
    if key=='cursor':
        s=f'<rect x="130" y="110" width="500" height="320" rx="18" fill="#14223A" stroke="{M}" stroke-width="4"/><rect x="330" y="430" width="100" height="40" fill="{M}"/>'
        s+=f'<polygon points="380,240 380,300 395,286 410,316 422,310 408,280 428,280" fill="{c}"/>'+t(380,190,'Klicken · Scrollen · Schreiben',26,W)
        s+=t(380,540,'Prüfung nach 90 Tagen',26,c)
        return svg(s)
    if key=='p_paradromics':
        s=f'<rect x="230" y="150" width="300" height="300" rx="30" fill="#14223A" stroke="{c}" stroke-width="4"/>'
        s+=''.join(f'<circle cx="{262+(i%20)*12}" cy="{182+(i//20)*12}" r="3" fill="{c}"/>' for i in range(420))
        s+=t(380,500,'421 Elektroden (schematisch)',24,M)
        s+=t(380,545,'Ziel: Sprache und Computer-Steuerung',24,W)
        return svg(s)
    return None
