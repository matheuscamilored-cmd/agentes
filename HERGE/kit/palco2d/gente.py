"""Personagens: cabeça que vira (yaw), rosto que reage, boca que fala, braço com cotovelo e mão com dedos."""
from palco import *
EXPR=dict( # sobrancelha: altura, inclinação(+ = triste/medo, - = raiva) ; palpebra 0..1 ; pupila ; boca: sorriso, abertura base, largura
 neutro=dict(b=0,i=0,p=.16,pu=1,s=.1,o=0,l=1),
 medo=dict(b=16,i=.55,p=.0,pu=.62,s=-.55,o=.12,l=.95),
 pavor=dict(b=22,i=.7,p=-.05,pu=.45,s=-.7,o=.55,l=1.05),
 raiva=dict(b=-10,i=-.75,p=.3,pu=.85,s=-.5,o=0,l=.9),
 riso=dict(b=12,i=.1,p=.42,pu=1,s=1.,o=.6,l=1.25),
 feliz=dict(b=10,i=.1,p=.2,pu=1.05,s=.9,o=.0,l=1.15),
 triste=dict(b=6,i=.7,p=.35,pu=1,s=-.5,o=0,l=.85),
 desconf=dict(b=-2,i=-.2,p=.42,pu=.9,s=-.15,o=0,l=.8),
 serio=dict(b=-6,i=-.25,p=.28,pu=.9,s=-.15,o=0,l=.9),
 prende=dict(b=18,i=.5,p=-.02,pu=.55,s=-.1,o=0,l=.55),
 fecha=dict(b=6,i=.3,p=1.,pu=1,s=-.2,o=0,l=.9))
def ex(a,b=None,t=0):
    e=dict(EXPR[a] if isinstance(a,str) else a)
    if b is not None:
        f=EXPR[b] if isinstance(b,str) else b; e={k:lp(e[k],f[k],t) for k in e}
    return e
BASE=dict(pele='#b97650',cabelo='#2b1a26',estilo='baguncado',roupa='#e9a62f',gola=None,olho='#5b3420',cab=(150,170),queixo=.72,idade=0,oculos=0,bigode=0,barba=0,brinco=0,batom=0,larg=1.0,manga=.62,cor_manga=None,calca='#2b3560',estampa=None,altura=1.0,xale=None)
def pessoa(**k): d=dict(BASE); d.update(k); return d
VOCE=pessoa(estilo='baguncado',roupa='#eda52c',pele='#b8744c',cabelo='#2a1826')
def _cab(p,yaw):
    rx,ry=p['cab']; q=p['queixo']; s=yaw*16
    return curva([(0,-ry),(rx*.72,-ry*.84),(rx*1.0,-ry*.25),(rx*.97,ry*.28),(rx*q+s,ry*.74),(rx*.3+s*1.3,ry*1.0),(-rx*.3+s*1.3,ry*1.0),(-rx*q+s,ry*.74),(-rx*.97,ry*.28),(-rx*1.0,-ry*.25),(-rx*.72,-ry*.84)])
def olho(c,x,y,rx,ry,p,e,look,lado,pisca,w=7):
    E=oval(x,y,rx,ry); pal=lp(e['p'],1,pisca); sk=p['pele']
    if pal>.93: # olho fechado de verdade: pálpebra na cor da pele, linha dos cílios embaixo, sem aro em volta
        c.drawPath(oval(x,y+ry*.05,rx*1.02,ry*.80),P(mix(sk,'#3a1540',.17))); y0=y+ry*.30; f=1 if e['i']>.25 else 0
        c.drawPath(curva([(x-rx*1.02,y0-ry*.16),(x-rx*.5,y0+ry*(.20-.14*f)),(x,y0+ry*(.30-.24*f)),(x+rx*.5,y0+ry*(.20-.14*f)),(x+rx*1.02,y0-ry*.16)],False,.5),P(INK,st=w*1.9))
        for q in(-.78,-.3,.3,.78): c.drawLine(x+rx*q,y0+ry*(.16-.1*f),x+rx*q*1.22,y0+ry*(.42-.1*f),P(INK,st=w*.95))
        c.drawPath(curva([(x-rx*.8,y-ry*.44),(x,y-ry*.72),(x+rx*.8,y-ry*.44)],False,.5),P(mix(sk,INK,.5),st=w*.7)); return
    c.save(); c.clipPath(E,doAntiAlias=True); c.drawPaint(P('#fff7ea')); c.drawPath(oval(x,y-ry*.75,rx*1.2,ry*.75),P('#cbb7cf',a=.75))
    ix,iy=x+look[0]*rx*.42,y+look[1]*ry*.38+ry*.04; ir=min(rx,ry)*.60
    c.drawCircle(ix,iy,ir,P(sh=grad(ix,iy+ir*.4,ir*1.3,[mix(p['olho'],'#ffb070',.55),p['olho'],mix(p['olho'],'#100818',.7)],[0,.6,1]))); c.drawCircle(ix,iy,ir,P(INK,st=4)); c.drawCircle(ix,iy,ir*.52*e['pu'],P('#0c0616'))
    c.drawCircle(ix-ir*.36,iy-ir*.42,ir*.30,P('#ffffff')); c.drawCircle(ix+ir*.38,iy+ir*.36,ir*.13,P('#ffffff',a=.8))
    if pal>-.04:
        yl=y-ry+max(0,pal)*2*ry*1.02; ti=e['i']*lado*ry*.30*(1-pisca)
        L=skia.Path(); L.moveTo(x-rx*1.4,y-ry*1.6); L.lineTo(x+rx*1.4,y-ry*1.6); L.lineTo(x+rx*1.4,yl+ti-ry*.0); L.quadTo(x,yl-ry*.22*(1-pal),x-rx*1.4,yl-ti); L.close()
        if pal>.02: c.drawPath(L,P(mix(sk,'#3a1540',.22))); c.drawPath(L,P(INK,st=w))
    c.restore(); c.drawPath(E,P(INK,st=w))
    # cílio de cima mais grosso
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x-rx*1.3,y-ry*1.4,x+rx*1.3,y-ry*.12)); c.drawPath(E,P(INK,st=w*1.7)); c.restore()
def boca(c,x,y,p,e,fala,w=7,dentes=1):
    l=48*e['l']*(1-.12*fala); s=e['s']; o=max(e['o'],fala*.85); d=o*62; sk=p['pele']; lab=p['batom']
    a=(x-l,y-s*15); b=(x+l,y-s*15); topo=y+s*9-d*.18; base=y+s*11+d
    if o<.07:
        risco(c,[a,(x-l*.5,y+s*6),(x,y+s*11),(x+l*.5,y+s*6),b],w)
        if lab: c.drawPath(curva([(x-l*.75,y+s*4),(x-l*.2,y+s*9-9),(x,y+s*10-6),(x+l*.2,y+s*9-9),(x+l*.75,y+s*4),(x,y+s*12+13)]),P(lab,a=.85)); risco(c,[a,(x,y+s*11),b],w*.8)
        risco(c,[(x-l*.34,y+s*11+24),(x+l*.34,y+s*11+24)],w*.6,mix(sk,INK,.45)); return
    q=skia.Path(); q.moveTo(*a); q.quadTo(x-l*.4,topo-3,x,topo); q.quadTo(x+l*.4,topo-3,*b); q.quadTo(x+l*.85,base-2,x,base); q.quadTo(x-l*.85,base-2,*a); q.close()
    if lab: c.drawPath(q,P(lab,st=w*3.2))
    c.drawPath(q,P('#4a1024')); c.save(); c.clipPath(q,doAntiAlias=True)
    c.drawPath(oval(x,base+d*.10,l*.62,d*.46),P('#d2566a'))
    if dentes: c.drawPath(rr(x-l*1.2,topo-30,l*2.4,30+min(18,6+d*.22),8),P('#fff6e6'))
    c.restore(); c.drawPath(q,P(INK,st=w))
    risco(c,[(x-l*.3,base+17),(x+l*.3,base+17)],w*.6,mix(sk,INK,.45))
def cabelo_tras(c,p,yaw,bal=0):
    rx,ry=p['cab']; k=p['cabelo']; e=p['estilo']; sm=mix(k,'#000010',.4)
    if e=='cacheado':
        R=rnd(4); cs=[oval((rx+30)*math.sin(a)*1.02+bal*(6 if a>1.8 or a<-1.8 else 2),-20-(ry+16)*math.cos(a)*(1 if abs(a)<1.7 else .95),62+R.random()*16,60+R.random()*14) for a in [x*.42 for x in range(-6,7)]]
        cs+=[oval(sx*(rx+22)+bal*7,ry*.75,58,64) for sx in(-1,1)]+[oval(sx*(rx+6)+bal*9,ry*1.15,52,54) for sx in(-1,1)]; tinta(c,uni(*cs),k,9)
    elif e=='longo': tinta(c,curva([(0,-ry-34),(rx*.95,-ry*.8),(rx*1.24,0),(rx*1.2+bal*6,ry*1.1),(rx*1.02+bal*12,ry*2.0),(rx*.45,ry*1.75),(-rx*.45,ry*1.75),(-rx*1.02+bal*12,ry*2.0),(-rx*1.2+bal*6,ry*1.1),(-rx*1.24,0),(-rx*.95,-ry*.8)]),k,9)
    elif e=='coque':
        o=oval(-yaw*20,-ry-46,66,56); tinta(c,o,k,9,som=oval(-yaw*20+20,-ry-26,60,46),somc=sm); [risco(c,[(-yaw*20-40+i*22,-ry-66+abs(i-2)*6),(-yaw*20-30+i*20,-ry-40),(-yaw*20-24+i*16,-ry-18)],4,sm) for i in range(4)]
    elif e=='chanel': tinta(c,curva([(0,-ry-26),(rx*.9,-ry*.8),(rx*1.2,-ry*.1),(rx*1.22+bal*5,ry*.75),(rx*.8,ry*.95),(-rx*.8,ry*.95),(-rx*1.22+bal*5,ry*.75),(-rx*1.2,-ry*.1),(-rx*.9,-ry*.8)]),k,9)
def cabelo_frente(c,p,yaw,bal=0):
    rx,ry=p['cab']; k=p['cabelo']; e=p['estilo']; y=yaw*24; lz=mix(k,'#a98bd0',.28); sm=mix(k,'#000010',.4)
    if e=='baguncado':
        pt=[(-rx*1.06,-ry*.02),(-rx*1.1,-ry*.5),(-rx*.98,-ry*.98),(-rx*.74,-ry*.98),(-rx*.62,-ry*1.25),(-rx*.3,-ry*1.14),(-rx*.06+bal*8,-ry*1.42),(rx*.16,-ry*1.16),(rx*.44+bal*6,-ry*1.32),(rx*.6,-ry*1.06),(rx*.92,-ry*1.02),(rx*1.02,-ry*.62),(rx*1.08,-ry*.4),(rx*1.05,-ry*.02),
            (rx*.93,-ry*.3),(rx*.8+y,-ry*.52),(rx*.55+y,-ry*.36),(rx*.42+y,-ry*.62),(rx*.1+y,-ry*.4),(-rx*.06+y,-ry*.66),(-rx*.36+y,-ry*.38),(-rx*.5+y,-ry*.62),(-rx*.78+y*.7,-ry*.34),(-rx*.92,-ry*.34)]
        q=curva(pt,True,.42); tinta(c,q,k,9,som=poli([(rx*.42,-ry*1.5),(rx*1.4,-ry*1.4),(rx*1.3,0),(rx*.9,0),(rx*.86,-ry*.6),(rx*.62,-ry*.9),(rx*.6,-ry*.62),(rx*.34,-ry*.95)]),somc=sm)
        for a,b,d in((-.5,-1.0,-.38),(-.08,-1.12,-.02),(.36,-1.05,.3)): risco(c,[(rx*a,ry*b),(rx*(a+d)/2+y*.4,-ry*.86),(rx*d+y*.7,-ry*.72)],7,lz)
    elif e=='curto' or e=='topete':
        tp=.34 if e=='topete' else .12
        if e=='topete': pts=[(-rx*1.05,ry*.02),(-rx*1.07,-ry*.45),(-rx*.98,-ry*.86),(-rx*.92,-ry*1.16),(-rx*.55,-ry*1.40),(-rx*.05+bal*5,-ry*1.36),(rx*.5,-ry*1.30),(rx*.92,-ry*1.02),(rx*1.07,-ry*.5),(rx*1.05,ry*.02),(rx*.93,-ry*.30),(rx*.84+y*.6,-ry*.60),(rx*.4+y,-ry*.76),(-rx*.1+y,-ry*.72),(-rx*.55+y,-ry*.80),(-rx*.84+y*.6,-ry*.56),(-rx*.93,-ry*.28)]
        else: pts=[(-rx*1.05,ry*.02),(-rx*1.07,-ry*.5),(-rx*.86,-ry*1.02),(-rx*.35,-ry*1.18),(rx*.25,-ry*1.19),(rx*.8,-ry*1.03),(rx*1.07,-ry*.5),(rx*1.05,ry*.02),(rx*.93,-ry*.34),(rx*.74+y,-ry*.60),(rx*.45+y,-ry*.66),(rx*.2+y,-ry*.58),(-rx*.1+y,-ry*.70),(-rx*.35+y,-ry*.58),(-rx*.76+y,-ry*.58),(-rx*.93,-ry*.32)]
        q=curva(pts,True,.45)
        tinta(c,q,k,9,som=poli([(rx*.5,-ry*1.6),(rx*1.4,-ry*1.4),(rx*1.3,.1*ry),(rx*.9,.1*ry),(rx*.9,-ry*.55),(rx*.66,-ry*.85)]),somc=sm)
        for i in range(5): u=i/4; risco(c,[(lp(-rx*.72,rx*.62,u)+y,-ry*(.70-.06*math.sin(u*3))),(lp(-rx*.62,rx*.72,u)+y*.5,-ry*(.98+tp*.3)),(lp(-rx*.38,rx*.9,u),-ry*(1.02+tp*.62*math.sin(.6+u*2.2)))],6,lz if i<3 else mix(k,INK,.4))
    elif e=='cacheado':
        R=rnd(9); cs=[oval(rx*(.92*math.sin(a))+y*.7,-ry*(.40+.58*math.cos(a)),50+R.random()*12,46+R.random()*10) for a in(-1.35,-.95,-.5,-.05,.4,.85,1.3)]; cs+=[oval(sx*rx*1.0,-ry*.12,40,48) for sx in(-1,1)]
        tinta(c,uni(*cs),k,9)
        for o,(a,b) in enumerate(((-.7,-.85),(-.25,-1.0),(.25,-.98),(.68,-.8))): c.drawArc(skia.Rect.MakeXYWH(rx*a+y*.6-22,ry*b-16,46,40),190,130,False,P(lz,st=7))
    elif e in('longo','chanel'):
        q=curva([(-rx*1.1,ry*.35),(-rx*1.14,-ry*.4),(-rx*.8,-ry*1.06),(0,-ry*1.2),(rx*.8,-ry*1.06),(rx*1.14,-ry*.4),(rx*1.1,ry*.35),(rx*.95,-ry*.05),(rx*.7+y,-ry*.5),(rx*.12+y,-ry*.72),(-rx*.35+y,-ry*.46),(-rx*.82+y*.6,-ry*.2),(-rx*.95,ry*.1)],True,.45); tinta(c,q,k,9)
        for i in(-2,-1,1,2): risco(c,[(rx*.1+i*16,-ry*1.08),(rx*.3*i+y*.4,-ry*.86),(rx*.42*i+y*.6,-ry*.64)],6,lz)
    elif e=='coque':
        q=curva([(-rx*1.05,ry*.0),(-rx*1.08,-ry*.5),(-rx*.75,-ry*1.02),(0,-ry*1.13),(rx*.75,-ry*1.02),(rx*1.08,-ry*.5),(rx*1.05,ry*.0),(rx*.9,-ry*.42),(rx*.5+y,-ry*.72),(y,-ry*.80),(-rx*.5+y,-ry*.72),(-rx*.9,-ry*.42)],True,.45); tinta(c,q,k,9)
        for i in(-3,-2,-1,1,2,3): risco(c,[(rx*.05*i-yaw*10,-ry*1.1),(rx*.17*i+y*.3,-ry*.95),(rx*.24*i+y*.6,-ry*.80)],4,sm)
    elif e=='calvo':
        for sx in(-1,1): tinta(c,curva([(sx*rx*1.06,ry*.1),(sx*rx*1.12,-ry*.3),(sx*rx*.95,-ry*.62),(sx*rx*.86,-ry*.3),(sx*rx*.92,ry*.05)]),k,9)
        c.drawPath(oval(-rx*.3+y,-ry*.8,40,16,-18),P('#ffffff',a=.35))
def rosto(c,p,e,yaw=0,pitch=0,look=(0,0),fala=0,pisca=0,suor=0,t=0,tremor=0,lagr=0,bal=0):
    rx,ry=p['cab']; sk=p['pele']; dk=mix(sk,'#4a1648',.34); f=yaw*46; g=pitch*30
    H_=_cab(p,yaw)
    for sx in(-1,1):
        ex_=sx*(rx+2)-yaw*30; tinta(c,oval(ex_,12+g*.5,27,38,sx*8),sk,8); risco(c,[(ex_+sx*6,-6+g*.5),(ex_+sx*13,8+g*.5),(ex_+sx*2,26+g*.5)],5,dk)
        if p['brinco']: tinta(c,oval(ex_+sx*4,62+g*.5,10,13),p['brinco'],5)
    lado=curva([(rx*.34+f*.3,-ry*1.1),(rx*1.3,-ry),(rx*1.3,ry*1.2),(-rx*.2,ry*1.2),(rx*.32,ry*.86),(rx*.62,ry*.2),(rx*.60,-ry*.4)])
    tinta(c,H_,sk,9,som=lado,somc=C(dk,.55))
    c.save(); c.clipPath(H_,doAntiAlias=True)
    for sx in(-1,1): c.drawPath(oval(sx*82+f,56+g,34,24),P('#e2465a',a=.20,blur=9))
    if p['barba']: c.drawPath(curva([(-rx*1.1,10),(-rx*.7+f,60+g),(-rx*.35+f,64+g),(f,56+g),(rx*.35+f,64+g),(rx*.7+f,60+g),(rx*1.1,10),(rx*1.1,ry*1.2),(-rx*1.1,ry*1.2)]),P(p['barba'],a=.9))
    if p['idade']:
        for s_ in(-1,1): risco(c,[(s_*46+f,44+g),(s_*62+f,74+g),(s_*60+f,98+g)],5,dk); risco(c,[(s_*60+f-26,58+g),(s_*60+f+6,66+g),(s_*60+f+32,54+g)],4,dk)
        for i in range(2): risco(c,[(-56+f,-96-i*20+g),(f,-103-i*20+g),(56+f,-96-i*20+g)],4,dk)
        for i in(-1,0,1): risco(c,[(i*18+f,ry*.62+g-4),(i*20+f,ry*.62+16+g)],3.5,dk)
    c.restore()
    tr_=(ruido(t*9,1)*2.2*tremor,ruido(t*8,5)*2.2*tremor)
    for sx in(-1,1):
        far=max(0,-sx*yaw); ox=sx*(63-far*9)+f; oy=-8+g; w_=42*(1-.24*far)
        olho(c,ox,oy,w_,48 if not p['idade'] else 40,p,e,look,sx,pisca)
        # olheira
        risco(c,[(ox-w_*.6,oy+57),(ox,oy+64),(ox+w_*.6,oy+57)],4,dk)
        by=oy-68-e['b']; inc=-e['i']*18*sx; bw=46*(1-.2*far); kb=mix(p['cabelo'],INK,.3) if not p['idade'] else mix(p['cabelo'],'#555060',.35)
        c.drawPath(fita([(ox-bw,by+4+inc*(1)+(4 if sx>0 else 10)),(ox,by-6),(ox+bw,by+4-inc+(10 if sx>0 else 4))],[7 if sx<0 else 10,10,10 if sx<0 else 7]),P(kb)); 
    if p['oculos']:
        for sx in(-1,1): ox=sx*(63-max(0,-sx*yaw)*9)+f; q=oval(ox,g-4,56,56) if p['oculos']==1 else rr(ox-56,g-50,112,92,26); c.drawPath(q,P('#bfe3ff',a=.13)); c.drawPath(q,P('#3b2440',st=9)); risco(c,[(ox-26,g-34),(ox-6,g-44)],7,'#ffffff',.55)
        risco(c,[(-10+f,g-8),(f,g-14),(10+f,g-8)],8,'#3b2440')
    risco(c,[(f*1.25-4,34+g),(f*1.25+14*(1 if yaw>=0 else -1),52+g),(f*1.25-6*(1 if yaw>=0 else -1),58+g)],7,mix(sk,INK,.62))
    bx,by=f*1.12+tr_[0],100+g+tr_[1]; boca(c,bx,by,p,e,fala)
    if p['bigode']: tinta(c,curva([(bx,by-24),(bx+34,by-32),(bx+68,by-6),(bx+34,by-8),(bx,by-6),(bx-34,by-8),(bx-68,by-6),(bx-34,by-32)]),p['bigode'],6)
    cabelo_frente(c,p,yaw,bal)
    if suor:
        for i,(x,y,z) in enumerate(((-108,-40,1.),(112,10,.85),(-88,60,.7),(70,-92,.75))[:int(1+suor*3)]):
            k=(t*.35+i*.37)%1; yy=y+k*46; a=min(1,(1-k)*3)*min(1,k*6); q=skia.Path(); s=15*z; xx=x+f*.4; q.moveTo(xx,yy-s*1.7); q.quadTo(xx+s*1.15,yy,xx,yy+s); q.quadTo(xx-s*1.15,yy,xx,yy-s*1.7); q.close(); c.drawPath(q,P('#d5efff',a=a)); c.drawPath(q,P(INK,st=5,a=a)); c.drawCircle(xx-s*.25,yy+s*.1,s*.22,P('#ffffff',a=a))
    if lagr:
        for sx in(-1,1): ox=sx*66+f; q=curva([(ox-10,40+g),(ox+8,40+g),(ox+12,60+lagr*70+g),(ox,76+lagr*70+g),(ox-13,60+lagr*70+g)]); c.drawPath(q,P('#cfeaff',a=.85)); c.drawPath(q,P(INK,st=4))
def mao(c,x,y,ang,p,pose='aberta',s=1.0,lado=1,cor=None,dedo_l=1.0,garra=None):
    """mão com o pulso em (x,y), dedos apontando para -y girados em ang graus; lado=1 polegar à esquerda da tela"""
    sk=cor or p['pele']; c.save(); c.translate(x,y); c.rotate(ang); c.scale(s*lado,s); L=dedo_l
    P_={'aberta':[[(-24,-52),(-40,-92),(-46,-128)],[(-8,-58),(-12,-108),(-13,-146)],[(10,-58),(16,-104),(20,-138)],[(26,-50),(38,-86),(46,-112)]],
        'espalha':[[(-26,-50),(-54,-90),(-70,-120)],[(-8,-58),(-16,-110),(-20,-150)],[(12,-58),(26,-106),(36,-142)],[(28,-46),(58,-76),(78,-98)]],
        'aponta':[[(-20,-54),(-22,-104),(-22,-150)],[(-4,-58),(-2,-84),(4,-58)],[(12,-56),(16,-80),(20,-54)],[(26,-48),(31,-68),(33,-44)]],
        'punho':[[(-24,-50),(-25,-76),(-18,-52)],[(-8,-56),(-8,-82),(0,-56)],[(10,-56),(12,-80),(18,-54)],[(26,-48),(30,-68),(32,-44)]],
        'segura':[[(-24,-44),(6,-70),(38,-60)],[(-20,-28),(12,-50),(42,-40)],[(-16,-10),(14,-28),(40,-20)],[(-10,6),(14,-8),(34,-2)]],
        'garra':[[(-24,-50),(-52,-104),(-38,-150)],[(-8,-58),(-20,-124),(-4,-172)],[(12,-58),(14,-120),(30,-162)],[(28,-48),(48,-96),(62,-128)]],
        'relax':[[(-22,-50),(-28,-86),(-22,-112)],[(-7,-56),(-9,-98),(-3,-126)],[(10,-56),(12,-94),(16,-118)],[(25,-48),(30,-78),(32,-98)]]}[pose]
    pol={'aberta':[(-34,-14),(-66,-36),(-82,-66)],'espalha':[(-34,-12),(-74,-26),(-100,-48)],'aponta':[(-30,-20),(-28,-46),(-6,-50)],'punho':[(-32,-20),(-22,-44),(8,-40)],'segura':[(-30,-20),(-20,-60),(8,-86)],'garra':[(-34,-12),(-76,-40),(-84,-86)],'relax':[(-34,-14),(-54,-40),(-54,-70)]}[pose]
    P_=[[(a[0]*(1 if i==0 else 1),a[1]*(1 if i==0 else lp(1,L,i/2))) for i,a in enumerate(d)] for d in P_]
    palma=curva([(-30,6),(-38,-24),(-32,-56),(0,-66),(32,-54),(37,-20),(28,8)]); wd=21
    c.drawPath(palma,P(INK,st=16))
    for d in ([pol]+P_ if pose not in('segura','punho','aponta') else P_+[pol]):
        q=curva(d,False,.5); c.drawPath(q,P(INK,st=wd+15)); 
    c.drawPath(palma,P(sk))
    ordem=[pol]+P_ if pose not in('segura','punho','aponta') else P_+[pol]
    for d in ordem:
        q=curva(d,False,.5)
        if pose in('segura','punho','aponta'): c.drawPath(q,P(INK,st=wd+13))
        c.drawPath(q,P(sk,st=wd))
        if garra:
            a,b=d[-2],d[-1]; dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy) or 1; dx/=n;dy/=n; g=garra; q2=poli([(b[0]-dy*9,b[1]+dx*9),(b[0]+dx*g,b[1]+dy*g),(b[0]+dy*9,b[1]-dx*9)]); c.drawPath(q2,P(INK,st=7)); c.drawPath(q2,P('#1a1016'))
    if pose in('aberta','espalha','relax'): c.drawPath(curva([(-22,2),(-26,-22),(-20,-44),(18,-44),(24,-18),(20,4)]),P(sk)); risco(c,[(-20,-14),(-4,-26),(4,-44)],4,mix(sk,INK,.4))
    c.restore()
def cotovelo(a,b,L1,L2,dobra=1):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1e-3,math.hypot(dx,dy)); m=min(d,(L1+L2)*.999); k=(L1*L1-L2*L2+m*m)/(2*m); h=math.sqrt(max(0,L1*L1-k*k)); ux,uy=dx/d,dy/d; return (a[0]+ux*k-uy*h*dobra,a[1]+uy*k+ux*h*dobra),(a[0]+ux*m,a[1]+uy*m)
def tubo(path,w,pe=None,cap=False):
    p=skia.Paint(AntiAlias=True); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join)
    if cap: p.setStrokeCap(skia.Paint.kRound_Cap)
    if pe: p.setPathEffect(pe)
    d=skia.Path(); r=p.getFillPath(path,d); return d
def braco(c,a,b,p,dobra=1,w=66,L=(215,205),pose='relax',lado=1,ang=None,s=1.0,manga=None,mostra_mao=True,reto=False,item=None,**km):
    """ombro a, pulso b. manga: fração do braço coberta"""
    e,b=cotovelo(a,b,L[0],L[1],dobra); cm=p['cor_manga'] or p['roupa']; mg=p['manga'] if manga is None else manga; sk=p['pele']
    q=curva([a,(lp(a[0],e[0],.55),lp(a[1],e[1],.55)),(e[0]*.96+(a[0]+b[0])*.02,e[1]*.96+(a[1]+b[1])*.02),(lp(e[0],b[0],.45),lp(e[1],b[1],.45)),b],False,.5) if not reto else poli([a,b],False)
    an=math.degrees(math.atan2(b[1]-e[1],b[0]-e[0]))+90 if ang is None else ang
    frente=pose in('segura','punho','aponta')
    if mostra_mao and not frente: mao(c,b[0],b[1],an,p,pose,s,lado,**km)
    c.drawPath(q,P(INK,st=w*.74+17)); c.drawPath(q,P(sk,st=w*.74)); 
    c.save(); c.clipPath(tubo(q,w*.74,None,True),doAntiAlias=True); c.drawPath(tr(q,skia.Matrix.Translate(w*.30,8)),P(mix(sk,'#4a1648',.34),st=w*.40,a=.6)); c.restore()
    if mg>0:
        m=skia.PathMeasure(q,False); tot=m.getLength(); r=skia.Path(); m.getSegment(0,tot*mg,r,True)
        T=tubo(r,w); O=oval(a[0],a[1],w*.5,w*.5); [c.drawPath(z,P(INK,st=18)) for z in(T,O)]; [c.drawPath(z,P(cm)) for z in(T,O)] # sem união de formas: com o braço quase reto ela falhava e a manga sumia
        c.save(); c.clipPath(T,doAntiAlias=True); c.drawPath(tr(r,skia.Matrix.Translate(w*.30,8)),P(mix(cm,'#2a1450',.38),st=w*.46)); dk=mix(cm,INK,.42)
        if mg>.4: ex_,ey_=e; risco(c,[(ex_-w*.3,ey_-10),(ex_,ey_+2),(ex_+w*.24,ey_-8)],5,dk); risco(c,[(ex_-w*.2,ey_+14),(ex_+w*.1,ey_+20)],5,dk)
        # punho da manga
        pz=skia.Path(); m.getSegment(tot*mg-13,tot*mg,pz,True); c.drawPath(pz,P(mix(cm,INK,.25),st=w*1.2,cap=False)); c.restore()
    if item: item(c,b[0],b[1])
    if mostra_mao and frente: mao(c,b[0],b[1],an,p,pose,s,lado,**km)
    return e,b
def corpo(c,p,resp=0,costas=False,pernas=False,saia=False,t=0):
    """tronco: pescoço em (0,0). ombros em y~60"""
    l=p['larg']; cr=p['roupa']; sk=p['pele']; r=resp*5; ow=150*l
    if pernas is not False and pernas is not None:
        sap=p.get('sapato') or '#33233f'
        for sx in((-1,1) if pernas is True or len(pernas)>2 or pernas[1]<0 else (1,-1)): # a perna de longe primeiro
            if pernas is True: hx,kx,fx,fy,kl=sx*62*l,sx*60*l,sx*58*l,1084,0
            else: ph=pernas[0]+(0 if sx<0 else math.pi); am=pernas[1]; fr=len(pernas)>2; la=0 if fr else min(1,abs(am)/40); hx=sx*(56-14*la)*l; fx=sx*(54-34*la)*l+(0 if fr else math.sin(ph)*am); fy=1084-max(0,math.cos(ph))*abs(am)*(1.25 if fr else .75)-abs(math.sin(ph))*abs(am)*.10; kx=(hx+fx)/2+max(0,math.cos(ph))*(sx*abs(am)*.22 if fr else am*.55); 
            ky=lp(560,fy,.50); q=curva([(hx,540),(lp(hx,kx,.6),lp(540,ky,.6)),(kx,ky),(lp(kx,fx,.6),lp(ky,fy,.6)),(fx,fy)],False,.5)
            s1=1 if pernas is True or am>=0 else -1; d_=sx*8 if pernas is True else s1*22
            tinta(c,curva([(fx-40*l,fy-8),(fx+40*l,fy-8),(fx+(44+max(0,d_))*l,fy+42),(fx+30*l,fy+52),(fx-30*l,fy+52),(fx-(44+max(0,-d_))*l,fy+42)],True,.4),sap,8)
            c.drawPath(q,P(INK,st=92*l+18,cap=False)); c.drawPath(q,P(p['calca'],st=92*l,cap=False)); c.save(); c.clipPath(tubo(q,92*l),doAntiAlias=True); c.drawPath(tr(q,skia.Matrix.Translate(36*l,0)),P(mix(p['calca'],'#1a1040',.40),st=52*l,cap=False)); c.restore(); c.drawLine(fx-46*l,fy,fx+46*l,fy,P(INK,st=8))
    tinta(c,curva([(-46,-70),(46,-70),(50,40),(72,74),(-72,74),(-50,40)],True,.3),mix(sk,'#4a1648',.22),8)
    if saia: q=curva([(-ow*.55,30-r),(0,58-r),(ow*.55,30-r),(ow,74-r),(ow*1.02,260),(ow*.86,420),(ow*1.25,820),(ow*1.35,1010),(0,1040),(-ow*1.35,1010),(-ow*1.25,820),(-ow*.86,420),(-ow*1.02,260),(-ow,74-r)],True,.42)
    else: q=curva([(-ow*.42,24-r),(0,60-r) if not costas else (0,26-r),(ow*.40,20-r),(ow*.80,58-r),(ow*1.04,128-r),(ow*.93+r,330),(ow*.90,600),(0,622),(-ow*.90,600),(-ow*.93-r,330),(-ow*1.04,128-r),(-ow*.80,58-r)],True,.42)
    tinta(c,q,cr,9,som=curva([(ow*.30,0),(ow*1.4,40),(ow*1.5,1100),(ow*.1,1100),(ow*.42,640),(ow*.55,300)]))
    c.save(); c.clipPath(q,doAntiAlias=True); dk=mix(cr,INK,.42)
    for x0,y0,x1,y1 in((-ow*.7,330,-ow*.46,420),(-ow*.8,430,-ow*.44,500),(ow*.52,380,ow*.8,330)): risco(c,[(x0,y0),((x0+x1)/2,(y0+y1)/2+16),(x1,y1)],6,dk)
    if p['estampa'] and not costas: p['estampa'](c,ow,q)
    c.restore()
    if not costas:
        g=p['gola'] or mix(cr,INK,.3); risco(c,[(-ow*.42,24-r),(-ow*.2,58-r),(0,72-r),(ow*.2,58-r),(ow*.42,24-r)],20,INK); risco(c,[(-ow*.42,24-r),(-ow*.2,58-r),(0,72-r),(ow*.2,58-r),(ow*.42,24-r)],10,g)
    if p['xale']:
        x=p['xale']; z=curva([(-70,20-r),(-ow*1.02,70-r),(-ow*1.16,230),(-ow*.7,330),(-20,250),(0,190),(20,250),(ow*.7,330),(ow*1.16,230),(ow*1.02,70-r),(70,20-r),(0,120-r)],True,.42); tinta(c,z,x,9,som=curva([(ow*.3,0),(ow*1.4,40),(ow*1.4,400),(ow*.4,400)]))
        for i in range(-6,7):
            if abs(i)>0: risco(c,[(i*ow*.17,318-abs(abs(i)-4)*14),(i*ow*.175,352-abs(abs(i)-4)*14)],5,mix(x,INK,.4))
def nuca(c,p,roll=0,bal=0):
    """cabeça vista de costas"""
    rx,ry=p['cab']; k=p['cabelo']; lz=mix(k,'#a98bd0',.28); e=p['estilo']
    for sx in(-1,1): tinta(c,oval(sx*(rx+4),14,26,38,sx*8),p['pele'],8)
    if e in('cacheado','longo','chanel'): cabelo_tras(c,p,0,bal)
    if e=='calvo': tinta(c,_cab(p,0),p['pele'],9); tinta(c,curva([(-rx*1.05,-ry*.2),(0,ry*.0),(rx*1.05,-ry*.2),(rx*.95,ry*.62),(0,ry*.8),(-rx*.95,ry*.62)]),k,9); return
    if e=='coque': cabelo_tras(c,p,0)
    q=curva([(0,-ry*1.12),(rx*.8,-ry*1.0),(rx*1.1,-ry*.3),(rx*1.04,ry*.42),(rx*.72,ry*.86),(rx*.36,ry*.80),(0,ry*.94),(-rx*.36,ry*.80),(-rx*.72,ry*.86),(-rx*1.04,ry*.42),(-rx*1.1,-ry*.3),(-rx*.8,-ry*1.0)],True,.5)
    if e=='baguncado': q=uni(q,curva([(-rx*.7,-ry*.9),(-rx*.62,-ry*1.26),(-rx*.3,-ry*1.12),(-rx*.05+bal*8,-ry*1.42),(rx*.16,-ry*1.14),(rx*.44+bal*6,-ry*1.32),(rx*.7,-ry*.9)],True,.4))
    tinta(c,q,k,9,som=curva([(rx*.3,-ry*1.3),(rx*1.3,-ry),(rx*1.3,ry*1.2),(rx*.2,ry*1.2),(rx*.6,0)]),somc=mix(k,'#000010',.4))
    for i in(-2,-1,0,1,2): risco(c,[(i*rx*.12,-ry*.8),(i*rx*.34,-ry*.1),(i*rx*.38,ry*.5)],6,lz,.8)
def _dobra(a,b,L,sx):
    """cotovelo natural: mão no alto ou embaixo abre para fora; mão na altura do peito, cotovelo para baixo"""
    e1,_=cotovelo(a,b,L[0],L[1],1); e2,_=cotovelo(a,b,L[0],L[1],-1)
    if -60<b[1]<235 or sx*b[0]<20: return 1 if e1[1]>e2[1] else -1
    return 1 if sx*e1[0]>sx*e2[0] else -1
def gente(c,p,x,y,s=1.0,t=0,e='neutro',yaw=0,pitch=0,roll=0,look=(0,0),fala=0,pisca=None,be=None,bd=None,costas=False,pernas=False,saia=False,suor=0,tremor=0,lagr=0,lean=0,seed=0,frente=None,resp=1.0,hx=0,hy=0):
    """be/bd: dict(b=(x,y),dobra,pose,...) braço esquerdo/direito da TELA, em coordenadas locais. atras=True desenha antes do corpo"""
    if isinstance(e,str): e=ex(e)
    if pisca is None: k=(t*.31+seed*.37)%1; pisca=1-abs(k-.5)/.022 if abs(k-.5)<.022 else 0
    c.save(); c.translate(x,y); c.scale(s*p['altura'],s*p['altura']); c.rotate(lean)
    rs=math.sin(t*2.1+seed)*resp; tx,ty=ruido(t*10,seed)*3*tremor,ruido(t*11,seed+3)*2*tremor; c.translate(tx,ty); ow=150*p['larg']; bal=ruido(t,seed,.7)*.5
    def br(d,sx):
        d=dict(d); at=d.pop('atras',False); b=d.pop('b'); a=d.pop('a',(sx*(ow-26),92)); d.setdefault('dobra',_dobra(a,b,d.get('L',(215,205)),sx)); d.setdefault('lado',-sx*-1); return lambda: braco(c,a,b,p,**d),at
    L=[br(d,sx) for d,sx in((be,-1),(bd,1)) if d]
    for f_,at in L:
        if at: f_()
    c.save(); c.translate(hx,-190-rs*3+hy); c.rotate(roll); (cabelo_tras(c,p,yaw,bal) if not costas else None); c.restore()
    corpo(c,p,rs,costas,pernas,saia,t)
    c.save(); c.translate(hx+yaw*10,-190-rs*3+hy); c.rotate(roll)
    if costas: nuca(c,p,roll,bal)
    else: rosto(c,p,e,yaw,pitch,look,fala,pisca,suor,t,tremor,lagr,bal)
    c.restore()
    if frente: frente(c)
    for f_,at in L:
        if not at: f_()
    c.restore()
def anda(ph,am,corre=0,frente=0,bra=1.,larg=1.,so=None,atras=True):
    """passo certo: devolve pernas=, be=, bd=. Braço ao contrário da perna do mesmo lado, cotovelo só dobra para a frente. am>0 anda para a direita, am<0 para a esquerda.
    corre: cotovelo a 90 graus; frente: vem ou vai na direção da câmera (mão sobe e desce em vez de ir para o lado); so='be' ou 'bd' quando a outra mão está ocupada"""
    d=1 if am>=0 else -1; r=dict(pernas=(ph,am,1) if frente else (ph,am)); R=math.radians
    for k,sx in(('be',-1),('bd',1)):
        if so and k!=so: continue
        f=-(math.cos if frente else math.sin)(ph+(0 if sx<0 else math.pi))*bra; f=f*(1.12-.12*f*f)
        if frente: g=max(0,f); r[k]=dict(b=(sx*(180-14*f),(300-70*f) if corre else 494-44*g),pose='punho' if corre else 'relax',**({} if corre else dict(L=(213-14*g,204-24*g)))); continue
        th=R(6+44*f) if corre else R(2+19*f); fl=R(86+16*f) if corre else R(15+12*f); ax,ay=sx*(150*larg-26),92; ex_,ey_=ax+215*d*math.sin(th),ay+215*math.cos(th)
        r[k]=dict(b=(ex_+205*d*math.sin(th+fl),ey_+205*math.cos(th+fl)),dobra=d,pose='punho' if corre else 'relax',atras=bool(atras and sx==d))
    return r
def pisa(ph,amp): return abs(math.sin(ph))*amp-amp*.5 # corpo mais baixo quando os dois pés tocam o chão
def camisa_aberta(cor='#e39a2b',cam='#f4efe6'):
    """camisa de botão aberta por cima da camiseta"""
    def f(c,ow,q):
        meio=curva([(-ow*.42,0),(ow*.40,0),(ow*.34,200),(ow*.40,640),(-ow*.30,640),(-ow*.26,300)],True,.4); c.drawPath(meio,P(cam)); c.save(); c.clipPath(meio); c.drawPath(curva([(ow*.10,0),(ow*.6,0),(ow*.6,700),(ow*.02,700),(ow*.16,300)]),P(mix(cam,'#3a2a70',.30))); risco(c,[(-ow*.16,300),(-ow*.02,340),(ow*.12,320)],6,mix(cam,INK,.4)); risco(c,[(-ow*.2,470),(0,500)],6,mix(cam,INK,.4)); c.restore()
        risco(c,[(-ow*.42,0),(-ow*.27,300),(-ow*.30,640)],9); risco(c,[(ow*.40,0),(ow*.34,200),(ow*.40,640)],9)
        for sx,x in((-1,-ow*.44),(1,ow*.44)): tinta(c,poli([(x-sx*6,10),(x-sx*ow*.20,70),(x-sx*ow*.02,150),(x+sx*ow*.16,70)]),mix(cor,'#ffffff',.10),7)
        for i in range(4): c.drawCircle(-ow*.36+i*1,210+i*105,7,P(INK))
    return f
def botoes(cor='#ffffff'):
    def f(c,ow,q):
        risco(c,[(0,70),(6,330),(0,640)],6,mix(cor,INK,.45))
        for i in range(5): c.drawCircle(-14,130+i*100,6,P(mix(cor,INK,.6)))
        for sx in(-1,1): tinta(c,poli([(sx*4,66),(sx*ow*.20,120),(sx*ow*.46,34),(sx*ow*.36,8)]),mix(cor,'#ffffff',.2),6)
    return f
def bolinhas(cor,n=26,r=8,s=1):
    def f(c,ow,q):
        R=rnd(s)
        for i in range(n): c.drawCircle(R.uniform(-ow,ow),70+R.random()*900,r*R.uniform(.7,1.2),P(cor))
    return f
VOCE=pessoa(estilo='baguncado',roupa='#e39a2b',pele='#b8744c',cabelo='#2a1826',estampa=camisa_aberta())
VO=pessoa(estilo='coque',cabelo='#cfc6d6',pele='#c98d66',idade=1,oculos=1,roupa='#f3ead9',xale='#8a4a7a',manga=.9,larg=.95,brinco='#e8c24a',olho='#4a3a2a')
PRIMA=pessoa(estilo='cacheado',cabelo='#4a2430',pele='#9a5f3f',roupa='#f6f0e4',batom='#b3304a',brinco='#f2c53d',manga=.0,larg=.88,queixo=.62)
NAMO=pessoa(estilo='topete',cabelo='#5a3a22',pele='#e3aa82',roupa='#eef3f6',barba='#9a6b50',manga=.5,larg=1.12,queixo=.8,estampa=botoes('#eef3f6'))
TIO=pessoa(estilo='calvo',cabelo='#5c4a52',pele='#c08058',roupa='#f1ece2',bigode='#4a3a42',manga=.45,larg=1.25,queixo=.86,cab=(158,162),estampa=botoes('#f1ece2'))
TIA=pessoa(estilo='chanel',cabelo='#8a3f2a',pele='#d79a72',roupa='#f7f1e8',batom='#c43a3a',brinco='#6ad0c0',manga=.3,larg=1.02,queixo=.68)
MAE=pessoa(estilo='longo',cabelo='#2f1c2e',pele='#b0704a',roupa='#fbf5ea',batom='#9a3a4a',manga=.4,larg=.92,queixo=.62)
PAI=pessoa(estilo='curto',cabelo='#3a2a34',pele='#a5683f',roupa='#e9eef0',barba='#4b2f2c',manga=.5,larg=1.18,queixo=.84)
AVO=pessoa(estilo='calvo',cabelo='#d8d2dc',pele='#cf9670',idade=1,oculos=2,bigode='#e2dde6',roupa='#f4eee2',manga=.8,larg=1.0,queixo=.74,estampa=botoes('#f4eee2'))
FAMILIA=[VOCE,VO,PRIMA,NAMO,TIO,TIA,MAE,PAI,AVO]
