"""Gente errada: homem/mulher de verdade que dá medo. Rosto fundo, olho pequeno que não pisca, sorriso parado."""
from monstro import *
import gente as _g
def rosto_sinistro(c,p,e,yaw=0,pitch=0,look=(0,0),fala=0,t=0,riso=.5):
    rx,ry=p['cab']; sk=p['pele']; esc=mix(sk,'#1a1030',.62); med=mix(sk,'#3a1c48',.36); f=yaw*50; g=pitch*30; ab=max(e['o']*.5 if False else 0,fala); K=p['sinistro']; bo=K.get('bone'); riso=e.get('riso',riso)
    for sx in(-1,1): ex_=sx*(rx+1)-yaw*30; tinta(c,oval(ex_,10,24,42,sx*8),sk,8,som=oval(ex_+sx*2,18,14,30)); risco(c,[(ex_+sx*4,-14),(ex_+sx*10,6),(ex_,28)],5,esc)
    q=curva([(0,-ry),(rx*.74,-ry*.86),(rx*1.0,-ry*.25),(rx*.95,ry*.16),(rx*.80+f*.15,ry*.52),(rx*.60+f*.3,ry*.98+ab*16),(rx*.24+f*.4,ry*1.20+ab*30),(-rx*.24+f*.4,ry*1.20+ab*30),(-rx*.60+f*.3,ry*.98+ab*16),(-rx*.80+f*.15,ry*.52),(-rx*.95,ry*.16),(-rx*1.0,-ry*.25),(-rx*.74,-ry*.86)])
    tinta(c,q,sk,9,som=curva([(rx*.24+f*.3,-ry*1.1),(rx*1.3,-ry),(rx*1.3,ry*1.4),(-rx*.1,ry*1.4),(rx*.24+f*.3,ry*.9),(rx*.50,ry*.2),(rx*.5,-ry*.4)]),somc=C(esc,.62))
    c.save(); c.clipPath(q,doAntiAlias=True)
    for sx in(-1,1):
        c.drawPath(curva([(sx*rx*1.05,ry*.10),(sx*rx*.62+f*.6,ry*.26),(sx*rx*.50+f*.5,ry*.62),(sx*rx*.62+f*.4,ry*.96),(sx*rx*1.05,ry*.86)]),P(esc,a=.55,blur=6))
        c.drawPath(oval(sx*62+f,-6+g,62,54),P('#160a22',a=.60,blur=13))
        risco(c,[(sx*30+f,40+g),(sx*60+f,64+g),(sx*92+f*.9,46+g)],4,esc,.9); risco(c,[(sx*36+f,54+g),(sx*62+f,78+g),(sx*88+f*.9,62+g)],3,esc,.7)
        risco(c,[(sx*36+f*1.1,58+g),(sx*70+f,92+g),(sx*(84+16*riso)+f*.9,140+g)],6,esc)
    for i in range(3): risco(c,[(-64+f,-84-i*17+g),(f,-90-i*17+g),(64+f,-84-i*17+g)],4,esc,.8)
    if K.get('barba',1): R=rnd(3); [c.drawCircle(f*.6+math.cos(a)*R.uniform(30,rx),ry*.75+R.uniform(-60,90),R.uniform(1.6,2.8),P(INK,a=.42)) for a in [R.uniform(0,6.28) for _ in range(110)]]
    if bo: c.drawPath(curva([(-rx*1.1,-ry),(rx*1.1,-ry),(rx*1.1,-10+g),(rx*.5+f,14+g),(-rx*.5+f,14+g),(-rx*1.1,-10+g)],True,.3),P('#0c0618',a=.60))
    c.restore()
    for sx in(-1,1):
        far=max(0,-sx*yaw); ox=sx*(60-far*10)+f; oy=-4+g; w_=33*(1-.25*far); h_=25
        E_=curva([(ox-w_,oy+sx*4),(ox-w_*.4,oy-h_*.86),(ox+w_*.45,oy-h_*.90),(ox+w_,oy-sx*4),(ox+w_*.45,oy+h_*.80),(ox-w_*.45,oy+h_*.84)],True,.5)
        c.save(); c.clipPath(E_,doAntiAlias=True); c.drawPaint(P('#efe6d4')); c.drawPath(oval(ox,oy-h_*.9,w_*1.3,h_*.8),P('#5a4060',a=.6)); [risco(c,[(ox+w_*z,oy+h_*.3),(ox+w_*z*.7,oy+h_*.1),(ox+w_*z*.45,oy+4)],1.8,'#b03a3a',.7) for z in(-.95,.95,-.8,.8)]
        ix,iy=ox+look[0]*w_*.44,oy+look[1]*h_*.36-1; c.drawCircle(ix,iy,11.5,P(p['olho'])); c.drawCircle(ix,iy,11.5,P(INK,st=3.5)); c.drawCircle(ix,iy,5,P('#05020a')); c.drawCircle(ix-3,iy-4,2.8,P('#fff'))
        c.restore(); c.drawPath(E_,P(INK,st=7)); risco(c,[(ox-w_*1.08,oy-h_*.1+sx*4),(ox-w_*.4,oy-h_*1.08),(ox+w_*.45,oy-h_*1.12),(ox+w_*1.08,oy-h_*.1-sx*4)],6)
        by=oy-46-e['b']*.5; ic=(e['i']*.5-.45)*14*sx; c.drawPath(fita([(ox-42,by-ic+6),(ox,by-5),(ox+42,by+ic+6)],[8,9,6] if sx>0 else [6,9,8]),P(mix(p['cabelo'],INK,.3)))
    risco(c,[(f*1.2-6,14+g),(f*1.35-15*(1 if yaw<=0 else -1),48+g),(f*1.3,64+g),(f*1.3+15*(1 if yaw<=0 else -1),58+g)],7,mix(sk,INK,.7))
    # sorriso: largo, parado, dente demais e todo igual
    L_=46+34*max(riso,0); cy=106+g; bx=f*1.12; cu=26*riso; d=8+16*max(riso,0)+ab*46
    if riso<.12 and ab<.08: risco(c,[(bx-40,cy+3),(bx,cy),(bx+40,cy+3)],7)
    else:
        m=curva([(bx-L_,cy-cu),(bx-L_*.5,cy+2),(bx,cy+6),(bx+L_*.5,cy+2),(bx+L_,cy-cu),(bx+L_*.6,cy+d*.8),(bx,cy+10+d),(bx-L_*.6,cy+d*.8)],True,.5); c.drawPath(m,P('#2a0812')); c.save(); c.clipPath(m,doAntiAlias=True)
        yt=lambda x:cy+6-(abs(x-bx)/L_)**1.6*(cu+4)
        for i in range(-7,8):
            x=bx+i*L_/7.2; tinta(c,rr(x-L_/14.6,yt(x)-14,L_/7.6,14+min(d*.62,24),4),mix('#efe3c2','#b99a6a',abs(i)/11),3.2)
        if ab<.35: [tinta(c,rr(bx+(i+.5)*L_/7.2-L_/14.6,yt(bx+i*L_/7.2)+10+d*.62,L_/7.6,30,4),'#cdb98e',3.2) for i in range(-6,6)]
        c.restore(); c.drawPath(m,P(INK,st=7)); [risco(c,[(bx+sx*L_,cy-cu),(bx+sx*(L_+10),cy-cu-9)],6) for sx in(-1,1)]
    risco(c,[(bx-20,cy+d+34),(bx+20,cy+d+34)],5,esc)
    if not bo: _g.cabelo_frente(c,p,yaw,0)
    else: bone(c,p,yaw,bo,K.get('logo'))
def bone(c,p,yaw,cor,logo=None):
    rx,ry=p['cab']; y=yaw*40; tinta(c,curva([(-rx*1.08,-ry*.40),(-rx*1.02,-ry*.92),(-rx*.55,-ry*1.30),(rx*.0,-ry*1.40),(rx*.55,-ry*1.30),(rx*1.02,-ry*.92),(rx*1.08,-ry*.40),(y*.6,-ry*.54)],True,.45),cor,10,som=curva([(rx*.3+y*.4,-ry*1.6),(rx*1.3,-ry*1.4),(rx*1.3,-ry*.2),(rx*.4+y*.4,-ry*.3),(rx*.52+y*.4,-ry*.9)]))
    risco(c,[(y*.4,-ry*1.38),(y*.7,-ry*1.0),(y*.8,-ry*.56)],5,mix(cor,INK,.5)); 
    if logo: tinta(c,rr(y*.8-46,-ry*1.02,92,56,10),'#f3ece0',6); texto(c,logo,y*.8,-ry*1.02+43,44,cor,'BarlowCondensed-Black')
    tinta(c,curva([(-rx*.98+y*.3,-ry*.46),(-rx*.5+y,-ry*.62),(rx*.5+y,-ry*.62),(rx*.98+y*.3,-ry*.46),(rx*.70+y*1.5,-ry*.28),(y*1.6,-ry*.22),(-rx*.70+y*1.5,-ry*.28)],True,.5),mix(cor,INK,.30),10)
_old=_g.rosto
def _rosto(c,p,e,*a,**k):
    if p.get('sinistro'): n=['yaw','pitch','look','fala','pisca','suor','t']; z=dict(zip(n,a)); z.update(k); return rosto_sinistro(c,p,e,z.get('yaw',0),z.get('pitch',0),z.get('look',(0,0)),z.get('fala',0),z.get('t',0),p['sinistro'].get('riso',.5))
    _old(c,p,e,*a,**k)
    if p.get('bone'): bone(c,p,a[0] if a else k.get('yaw',0),p['bone'],p.get('logo'))
_g.rosto=_rosto
_nu=_g.nuca
def _nuca(c,p,*a):
    _nu(c,p,*a); b=p.get('bone') or (p.get('sinistro') or {}).get('bone')
    if b: rx,ry=p['cab']; tinta(c,curva([(-rx*1.08,-ry*.10),(-rx*1.04,-ry*.86),(-rx*.55,-ry*1.26),(0,-ry*1.36),(rx*.55,-ry*1.26),(rx*1.04,-ry*.86),(rx*1.08,-ry*.10),(rx*.4,-ry*.16),(rx*.3,-ry*.4),(0,-ry*.5),(-rx*.3,-ry*.4),(-rx*.4,-ry*.16)],True,.4),b,10,som=curva([(rx*.3,-ry*1.6),(rx*1.3,-ry*1.4),(rx*1.3,0),(rx*.5,0),(rx*.55,-ry*.8)]))
_g.nuca=_nuca
def mau(e='neutro',riso=.5): d=ex(e); d['riso']=riso; return d
