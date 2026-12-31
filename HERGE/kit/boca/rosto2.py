"""rosto2.py - rosto novo do palco (31/12): olho amendoado que pisca por inteiro, boca com forma de cada som, nariz e sombra de cabelo.
Troca olho, boca, rosto e _cab dentro do modulo gente; o resto do boneco continua igual.
Importe antes de desenhar: `import rosto2`. A fala boa e' a do BocaPalco (boca_palco.py); `sons`/`trilha_boca`/`visema` sao o jeito antigo, por letra."""
import os,sys,math; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','palco2d'))
import gente as GE
from palco import *
# ---------- boca por som: (abertura, largura, arredonda, dente de cima, lingua)
VIS=dict(A=(.95,1.0,.0,.8,.7),E=(.58,1.12,.0,1.,.5),I=(.30,1.22,.0,1.,.2),O=(.66,.66,.8,.2,.4),U=(.34,.46,1.,.0,.1),M=(.0,.92,.0,0,0),F=(.13,.95,.0,1.,0),S=(.17,1.08,.0,1.,.1),L=(.34,1.0,.0,.7,1.),R=(.30,.9,.2,.5,.6),X=(.24,.70,.7,1.,0),_=(.0,1.0,.0,0,0))
MAPA={'á':'A','à':'A','â':'A','ã':'A','a':'A','é':'E','ê':'E','e':'E','i':'I','í':'I','ó':'O','ô':'O','õ':'O','o':'O','u':'U','ú':'U','m':'M','b':'M','p':'M','f':'F','v':'F','s':'S','z':'S','ç':'S','c':'S','t':'S','d':'S','n':'L','l':'L','r':'R','g':'R','q':'R','k':'R','j':'X','x':'X'}
class Fala(float):
    """volume da fala que carrega a forma da boca junto"""
    v=None
    def __new__(s,x,v=None): o=float.__new__(s,x); o.v=v; return o
    def __mul__(s,k): return Fala(float(s)*k,s.v)
    __rmul__=__mul__
def sons(palavra):
    w=palavra.lower().replace('qu','q').replace('ch','x').replace('lh','l').replace('nh','l').replace('rr','r').replace('ss','s').replace('gu','g').replace('h',''); L=[]
    ls=[z for z in w if z in MAPA]
    for i,z in enumerate(ls):
        k=MAPA[z]; vog=k in 'AEIOU'; fim=i==len(ls)-1
        if fim and z=='o': k='U'                       # o final soa u
        if fim and z=='e': k='I'
        if z=='m' and i and MAPA[ls[i-1]] in 'AEIOU' and (fim or MAPA[ls[i+1]] not in 'AEIOU'): k='L'      # vem, com, tem: nao fecha o labio (31/12)
        L.append((k,(1.5 if z in 'áéíóúâêôãõ' else 1.05) if vog else .5))
    return L or [('_',1.)]
def trilha_boca(item):
    """lista (tempo, visema) da fala inteira, no tempo da linha"""
    T=[]; t0=item['t0']; ant=None
    for w,a,b in item['w']:
        S=sons(w); tot=sum(d for _,d in S); x=t0+a
        if ant is None or t0+a-ant>.10: T.append((t0+a-.06,'_'))
        for k,d in S: q=(b-a)*d/tot; T.append((x+q*(.5 if k in 'AEIOU' else .4),k)); x+=q
        ant=t0+b; T.append((ant+.05,'_')) if w[-1] in '.,?!' else None
    T.append((ant+.10,'_')); return T
def visema(T,t):
    if t<=T[0][0] or t>=T[-1][0]: return VIS['_']
    for i in range(len(T)-1):
        a,ka=T[i]; b,kb=T[i+1]
        if a<=t<b: u=ss(t,a,b); return tuple(lp(x,y,u) for x,y in zip(VIS[ka],VIS[kb]))
    return VIS['_']
# ---------- cabeca
def _cab(p,yaw):
    rx,ry=p['cab']; q=p['queixo']; s=yaw*16; h=p['larg']>1.05
    return curva([(0,-ry),(rx*.70,-ry*.85),(rx*.985,-ry*.30),(rx*.955,ry*.20),(rx*(q*1.02)+s,ry*.66),(rx*(.34 if h else .25)+s*1.4,ry*(1.0 if h else 1.035)),(-rx*(.34 if h else .25)+s*1.4,ry*(1.0 if h else 1.035)),(-rx*(q*1.02)+s,ry*.66),(-rx*.955,ry*.20),(-rx*.985,-ry*.30),(-rx*.70,-ry*.85)],True,.5)
# ---------- olho
def olho(c,x,y,rx,ry,p,e,look,lado,pisca,w=7):
    sk=p['pele']; fem=bool(p['batom']); vel=p['idade']; pal=e['p']; op=cl(1-pal*.95,0,1.12)*(1-pisca); inc=e['i']; sorri=max(0,e['s'])*(.5+.5*cl(pal*2.4)) if pal>.1 else 0
    I,O_=x-lado*rx,x+lado*rx; yi=y+ry*.20; yo=y+ry*(.02 if not vel else .14)
    def lowr(u): b=ry*(.60-.34*sorri); return (lp(I,O_,u),lp(yi,yo,u)+b*math.sin(math.pi*u)**.8)
    def uppr(u):
        h=ry*1.12*math.sin(math.pi*u)**.62; tilt=ry*.30*inc*(u-.5)*2*(1-pisca)         # preocupado: o canto de fora cai
        ab=(lp(I,O_,u),lp(yi,yo,u)-h+tilt*math.sin(math.pi*u)); lo=lowr(u); return (ab[0],lp(lo[1]-1,ab[1],op))
    U=[i/10 for i in range(11)]; up=[uppr(u) for u in U]; lo=[lowr(u) for u in U]; E=curva(up+lo[-2:0:-1],True,.5)
    # sombra da orbita
    c.drawPath(oval(x,y-ry*.10,rx*1.28,ry*1.30),P(mix(sk,'#5a1f52',.42),a=.30,blur=9))
    if op>.06:
        c.save(); c.clipPath(E,doAntiAlias=True); c.drawPaint(P(sh=glin(x,y-ry,x,y+ry*.6,['#d9c9dc','#fffaf0','#fff4e6'],[0,.55,1])))
        ir=rx*.60*(.62+.38*min(1.1,e['pu'])); ix=x+look[0]*(rx*.50); iy=y+look[1]*ry*.40-ry*.10; cor=p['olho']
        c.drawCircle(ix,iy,ir,P(mix(cor,'#0c0616',.62))); c.drawCircle(ix,iy,ir*.88,P(sh=grad(ix,iy+ir*.55,ir*1.25,[mix(cor,'#ffb56a',.62),cor,mix(cor,'#0c0616',.55)],[0,.5,1])))
        c.drawCircle(ix,iy,ir*.46*(.7+.3*e['pu']),P('#0a0512'))
        q=curva([(a,b+ry*.36) for a,b in up]+[(up[-1][0],y-ry*2),(up[0][0],y-ry*2)],True,.4); c.drawPath(q,P('#2a1440',a=.34,blur=4))   # palpebra faz sombra no olho
        c.drawCircle(ix-ir*.34,iy-ir*.40,ir*.27,P('#ffffff')); c.drawCircle(ix+ir*.40,iy+ir*.42,ir*.13,P('#ffffff',a=.75)); c.restore()
    k=w/7*(rx/42)
    # linha de baixo, fina e so por fora
    ll=[lowr(u) for u in(.30,.5,.7,.86,1.)]; c.drawPath(fita(ll,[.6*k,1.8*k,2.6*k,3.*k,2.*k]),P(mix(sk,INK,.80)))
    # cilios de cima: traco que engrossa para fora
    lu=[uppr(u) for u in(0,.14,.34,.56,.78,.93,1.)]; fx=lado*(9 if fem else 3)*k; lu[-1]=(lu[-1][0]+fx,lu[-1][1]-(5 if fem else -1)*k*(1 if op>.3 else -.6)); c.drawPath(fita(lu,[1.5*k,4.*k,5.6*k,6.4*k,6.6*k,5.*k,1.2*k]),P(INK))
    if fem:
        for u,d in((.74,9),(.90,12)): a=uppr(u); c.drawPath(fita([a,(a[0]+lado*d*.5*k,a[1]-(d*.55 if op>.3 else -d*.4)*k),(a[0]+lado*d*k,a[1]-(d*.9 if op>.3 else -d*.6)*k)],[3.*k,2.2*k,.6*k]),P(INK))
    # dobra da palpebra
    if op>.25: cr=[(a,b-ry*(.24+.10*(1-op))) for a,b in(uppr(u) for u in(.18,.4,.62,.86))]; c.drawPath(fita(cr,[.8*k,2.2*k,2.4*k,.8*k]),P(mix(sk,INK,.52)))
# ---------- boca
def boca(c,x,y,p,e,fala,w=7,dentes=1):
    v=getattr(fala,'v',None); f=float(fala); s=e['s']; sk=p['pele']; lab=p['batom']; fem=bool(lab); L0=45*e['l']
    if v is not None: o=v[0]*(.40+.60*min(1,f*1.15)) if f>.03 else 0; o=max(o,e['o']*.25*(v[0]>.2)); l=L0*lp(1,v[1],min(1,f*2.2+.35)); r=v[2]; dt=v[3]; li=v[4]
    else: o=max(e['o'],f*.80); l=L0*(1-.10*f); r=.15*f; dt=1.; li=.7
    d=o*66; cant=s*13*(1-.55*r); cor_l=mix(sk,lab,.86) if fem else mix(sk,'#a8404e',.36)
    a=(x-l,y-cant); b=(x+l,y-cant); ink=mix(INK,'#3a0a22',.35)
    if o<.05:                                                        # fechada: linha que afina nos cantos + labio de baixo
        m=y+s*9; pts=[a,(x-l*.55,y+s*4.5-.5),(x,m),(x+l*.55,y+s*4.5-.5),b]
        up=[a,(x-l*.52,y+s*3-8),(x-l*.16,m-11),(x,m-8.5),(x+l*.16,m-11),(x+l*.52,y+s*3-8),b]; dn=[b,(x+l*.55,y+s*5+10),(x,m+15),(x-l*.55,y+s*5+10)]
        c.drawPath(curva(up+dn,True,.45),P(cor_l,a=.95 if fem else .55)); c.drawPath(fita(pts,[1.5,3.4,4.2,3.4,1.5]),P(ink))
        for sx in(-1,1): q=a if sx<0 else b; c.drawPath(fita([(q[0]-sx*3,q[1]-5),(q[0]+sx*4,q[1]),(q[0]-sx*1,q[1]+6)],[1.,3.,1.]),P(mix(sk,INK,.6)))
        c.drawPath(fita([(x-l*.36,m+25),(x,m+29),(x+l*.36,m+25)],[.8,2.6,.8]),P(mix(sk,INK,.38))); return
    topo=y+s*6-d*(.20+.10*r); base=y+s*9+d*(.86-.06*r); g=5.5 if fem else 4.
    def forma(gx,gt,gb):                                             # contorno da boca, inflado para virar labio
        A=(a[0]-gx,a[1]); B=(b[0]+gx,b[1]); k=.52+.16*r; ar=.55*r
        return curva([A,(x-l*k-gx*.5,lp(a[1],topo,.80+.12*r)-gt),(x-l*.15,topo-gt-(2.5 if gt else 0)),(x,topo-gt*.72),(x+l*.15,topo-gt-(2.5 if gt else 0)),(x+l*k+gx*.5,lp(b[1],topo,.80+.12*r)-gt),B,(x+l*(.66+.1*r)+gx*.5,lp(b[1],base,.72+.10*r)+gb*.7),(x,base+gb),(x-l*(.66+.1*r)-gx*.5,lp(a[1],base,.72+.10*r)+gb*.7)],True,.5)
    c.drawPath(forma(g*1.0,g*1.5,g*2.1),P(cor_l)); c.drawPath(forma(g*1.0,g*1.5,g*2.1),P(mix(sk,INK,.55),st=2.6,a=.8))
    q=forma(0,0,0); c.save(); c.clipPath(q,doAntiAlias=True); c.drawPaint(P(sh=glin(x,topo,x,base,['#2a0716','#571328','#3a0b1c'])))
    if li>.05: c.drawPath(oval(x,base+d*(.26-.20*li),l*.60,d*(.30+.12*li)),P(sh=glin(x,base-d*.4,x,base,['#e0707c','#b8415a'])))
    if dentes and dt>.05: hh=min(15,4+d*.26)*dt; c.drawPath(curva([(x-l*.86,topo-22),(x+l*.86,topo-22),(x+l*.80,topo+hh*.72),(x,topo+hh),(x-l*.80,topo+hh*.72)],True,.28),P(sh=glin(x,topo,x,topo+hh,['#d8c6cf','#fffaf0'],[0,.55])))
    c.restore(); c.drawPath(q,P(ink,st=4.6))
    c.drawPath(fita([(x-l*.32,base+g*2+13),(x,base+g*2+17),(x+l*.32,base+g*2+13)],[.8,2.6,.8]),P(mix(sk,INK,.36)))
# ---------- rosto
def rosto(c,p,e,yaw=0,pitch=0,look=(0,0),fala=0,pisca=0,suor=0,t=0,tremor=0,lagr=0,bal=0):
    rx,ry=p['cab']; sk=p['pele']; dk=mix(sk,'#4a1648',.34); f=yaw*46; g=pitch*30; H_=_cab(p,yaw); fem=bool(p['batom'])
    for sx in(-1,1):
        ex_=sx*(rx-2)-yaw*30; tinta(c,oval(ex_,14+g*.5,24,36,sx*8),sk,8,som=oval(ex_-sx*12,20+g*.5,16,30),somc=C(dk,.6)); risco(c,[(ex_+sx*5,-4+g*.5),(ex_+sx*12,9+g*.5),(ex_+sx*2,26+g*.5)],4,dk)
        if p['brinco']: tinta(c,oval(ex_+sx*3,60+g*.5,9,12),p['brinco'],4)
    lado=curva([(rx*.40+f*.3,-ry*1.1),(rx*1.3,-ry),(rx*1.3,ry*1.2),(-rx*.1,ry*1.2),(rx*.38,ry*.86),(rx*.66,ry*.2),(rx*.66,-ry*.4)])
    tinta(c,H_,sk,9,som=lado,somc=C(dk,.42))
    c.save(); c.clipPath(H_,doAntiAlias=True)
    c.drawPath(oval(-rx*.42+f*.6,-ry*.10,rx*.52,ry*.62),P(mix(sk,'#ffe2b8',.5),a=.26,blur=26))                               # luz macia no rosto
    for sx in(-1,1): c.drawPath(oval(sx*80+f,52+g,34,22),P('#e2465a',a=.24,blur=12))
    c.drawPath(oval(f*1.2,44+g,22,14),P('#e2465a',a=.16,blur=9))
    if p['barba']: c.drawPath(curva([(-rx*1.1,10),(-rx*.7+f,62+g),(-rx*.35+f,68+g),(f,60+g),(rx*.35+f,68+g),(rx*.7+f,62+g),(rx*1.1,10),(rx*1.1,ry*1.2),(-rx*1.1,ry*1.2)]),P(p['barba'],a=.80,blur=3))
    if p['idade']:
        for s_ in(-1,1): risco(c,[(s_*46+f,46+g),(s_*62+f,76+g),(s_*60+f,100+g)],4,dk); [risco(c,[(s_*106+f,-8+i*11+g),(s_*120+f,-13+i*15+g)],3,dk,.8) for i in range(3)]
        for i in range(2): risco(c,[(-52+f,-94-i*19+g),(f,-100-i*19+g),(52+f,-94-i*19+g)],3.5,dk,.8)
    # o cabelo faz sombra na testa
    c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(mix(sk,'#33104a',.62)),BM.kSrcIn),Alphaf=.50)); c.translate(5,17); GE.cabelo_frente(c,p,yaw,bal); c.restore()
    c.restore(); c.drawPath(H_,P(INK,st=9))
    tr_=(ruido(t*9,1)*2.2*tremor,ruido(t*8,5)*2.2*tremor)
    for sx in(-1,1):
        far=max(0,-sx*yaw); ox=sx*(62-far*9)+f; oy=-4+g; w_=(43 if fem else 40)*(1-.24*far)*(1 if not p['idade'] else .86); hy=(41 if fem else 37)*(1 if not p['idade'] else .84)
        olho(c,ox,oy,w_,hy,p,e,look,sx,pisca)
        if e['pu']<.7 or p['idade']: c.drawPath(fita([(ox-w_*.6,oy+hy*.98),(ox,oy+hy*1.12),(ox+w_*.6,oy+hy*.98)],[.6,2.2,.6]),P(dk))
        by=oy-hy*1.42-9-e['b']*.85; inc=-e['i']*17*sx; bw=47*(1-.2*far); kb=mix(p['cabelo'],INK,.35) if not p['idade'] else mix(p['cabelo'],'#555060',.35); gr=1.0 if not fem else .72
        A=(ox-bw,by+5+inc+(2 if sx>0 else 9)); B_=(ox+bw,by+5-inc+(9 if sx>0 else 2)); n_=A if sx>0 else B_; o_=B_ if sx>0 else A
        c.drawPath(fita([n_,(lp(n_[0],o_[0],.35),lp(n_[1],o_[1],.35)-8),(lp(n_[0],o_[0],.68),lp(n_[1],o_[1],.68)-9),o_],[6.5*gr,8.6*gr,6.6*gr,1.6*gr]),P(kb))
    if p['oculos']:
        for sx in(-1,1): ox=sx*(62-max(0,-sx*yaw)*9)+f; q=oval(ox,g,57,56) if p['oculos']==1 else rr(ox-57,g-46,114,92,28); c.drawPath(q,P('#bfe3ff',a=.13)); c.drawPath(q,P('#3b2440',st=7.5)); c.drawPath(fita([(ox-34,g-22),(ox-22,g-36),(ox-6,g-42)],[1,4,1]),P('#ffffff',a=.6))
        risco(c,[(-7+f,g-5),(f,g-10),(7+f,g-5)],7,'#3b2440')
    # nariz: sombra do lado + narina
    n=1 if yaw>=0 else -1; nx=f*1.28; nk=mix(sk,'#3a1238',.50); c.drawPath(curva([(nx+n*3,8+g),(nx+n*15,42+g),(nx+n*13,54+g),(nx-n*2,56+g),(nx+n*4,38+g)],True,.4),P(dk,a=.42)); c.drawPath(fita([(nx+n*15,42+g),(nx+n*15,53+g),(nx+n*3,58+g),(nx-n*11,55+g)],[1.4,3.4,3.6,1.4]),P(mix(sk,INK,.62))); c.drawPath(oval(nx-n*3,40+g,6,8),P('#ffffff',a=.22,blur=3))
    bx,by=f*1.12+tr_[0],98+g+tr_[1]; boca(c,bx,by,p,e,fala)
    if p['bigode']: tinta(c,curva([(bx,by-24),(bx+34,by-31),(bx+66,by-6),(bx+34,by-10),(bx,by-9),(bx-34,by-10),(bx-66,by-6),(bx-34,by-31)]),p['bigode'],5)
    GE.cabelo_frente(c,p,yaw,bal)
    if suor:
        for i,(x,y,z) in enumerate(((-108,-40,1.),(112,10,.85),(-88,60,.7),(70,-92,.75))[:int(1+suor*3)]):
            k=(t*.35+i*.37)%1; yy=y+k*46; a=min(1,(1-k)*3)*min(1,k*6); q=skia.Path(); s=11*z; xx=x+f*.4; q.moveTo(xx,yy-s*1.7); q.quadTo(xx+s*1.15,yy,xx,yy+s); q.quadTo(xx-s*1.15,yy,xx,yy-s*1.7); q.close(); c.drawPath(q,P('#d5efff',a=a*.9)); c.drawPath(q,P(INK,st=3.5,a=a)); c.drawCircle(xx-s*.25,yy+s*.1,s*.22,P('#ffffff',a=a))
    if lagr:
        for sx in(-1,1): ox=sx*66+f; q=curva([(ox-8,36+g),(ox+6,36+g),(ox+10,56+lagr*70+g),(ox,70+lagr*70+g),(ox-11,56+lagr*70+g)]); c.drawPath(q,P('#cfeaff',a=.85)); c.drawPath(q,P(INK,st=3))
GE._cab=_cab; GE.olho=olho; GE.boca=boca; GE.rosto=rosto
