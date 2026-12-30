"""As coisas que têm que dar medo. Mais detalhe, mais contraste e mais errado que os personagens."""
from gente import *
def dentes(c,sup,inf,n,seed,comp,cor='#d9cfa8',cima=True,ser=0):
    """dentes finos e tortos entre duas curvas; sup(u) dá o ponto da gengiva, inf(u) o lado oposto"""
    R=rnd(seed)
    for i in range(n):
        u0=i/n; u1=(i+1)/n; a=sup(u0+R.uniform(0,.12)/n); b=sup(u1-R.uniform(0,.1)/n); m=inf((u0+u1)/2); k=comp*R.uniform(.62,1.12)*(math.sin(math.pi*(u0+u1)/2)**.35)
        mx=(a[0]+b[0])/2; my=(a[1]+b[1])/2; tx=mx+(m[0]-mx)*k+R.uniform(-5,5); ty=my+(m[1]-my)*k; w=(b[0]-a[0])*R.uniform(.16,.34)
        q=skia.Path(); q.moveTo(a[0],a[1]); q.quadTo(a[0]+(tx-a[0])*.35-1,a[1]+(ty-a[1])*.7,tx-w,ty); q.quadTo(tx,ty+(3 if cima else -3),tx+w*.7,ty-(2 if cima else -2)); q.quadTo(b[0]+(tx-b[0])*.3+1,b[1]+(ty-b[1])*.7,b[0],b[1]); q.close()
        cc=mix(cor,R.choice(['#7a5a3a','#f2ecd2','#a98a5a','#efe6c0']),R.uniform(.1,.6)); g=glin(mx,my,tx,ty,[mix(cc,'#5a2a26',.65),cc,mix(cc,'#ffffff',.2)],[0,.4,1])
        c.drawPath(q,P(sh=g)); c.drawPath(q,P('#1c0b12',st=4.5)); 
        if R.random()<.5: c.drawLine(mx,my+(8 if cima else -8),tx,my+(ty-my)*.6,P('#5a3b2a',st=2,a=.7))
def fio(c,pts,w,cor): 
    n=len(pts); c.drawPath(fita(pts,[w*(1-i/(n-.6))**.7 for i in range(n)]),P(cor))
def cara(c,t,bo=.35,giro=0,olhar=(0,0),seed=1,pele='#aebcb6',cab='#0b0710',pinga=1,olho=1.0,arreg=1.0,inclina=0,cabelo=True,zoom_det=True):
    """cabeça da coisa: centro (0,0), ~150x190. bo: abertura da boca 0..1. giro -1..1"""
    R=rnd(seed); tk=math.floor(t*12)/12; f=giro*52; c.save(); c.rotate(inclina); esc=mix(pele,'#1c1430',.62); med=mix(pele,'#2c2440',.36)
    if cabelo:
        for sx in(-1,1):
            tinta(c,curva([(0,-215),(sx*120,-190),(sx*182,-60),(sx*188,90),(sx*176+ruido(t,2)*5,300),(sx*150,470+ruido(t,5)*6),(sx*118,380),(sx*96,430),(sx*80,240),(sx*60,0)],True,.4),cab,8)
    # crânio: testa alta, maçãs fundas, queixo comprido demais
    q=curva([(0,-198),(98,-176),(150,-86),(146,6),(122,70),(112+f*.2,128),(78+f*.35,196+bo*62),(30+f*.4,232+bo*84),(-30+f*.4,232+bo*84),(-78+f*.35,196+bo*62),(-112+f*.2,128),(-122,70),(-146,6),(-150,-86),(-98,-176)],True,.45)
    c.drawPath(q,P(sh=grad(f*.6,30,300,[mix(pele,'#ffffff',.10),pele,med,esc],[0,.36,.7,1])))
    c.save(); c.clipPath(q,doAntiAlias=True)
    c.drawPath(curva([(70+f,-230),(220,-200),(220,330),(20,330),(66+f,190),(98+f*.6,60),(84+f,-60)]),P(esc,a=.45))
    for sx in(-1,1):
        c.drawPath(curva([(sx*132+f*.4,50),(sx*92+f*.6,84),(sx*78+f*.5,150),(sx*96+f*.4,210),(sx*150,190)]),P(esc,a=.55,blur=8)) # bochecha funda
        c.drawOval(skia.Rect.MakeXYWH(sx*68+f-76,-66,152,140),P('#120914',a=.62,blur=20)) # olheira
    # veias e rachaduras
    for i in range(16):
        a=R.uniform(0,6.28); x,y=math.cos(a)*R.uniform(80,150)+f*.3,math.sin(a)*R.uniform(90,190)+10; pts=[(x,y)]
        for k in range(R.randint(3,5)): x+=R.uniform(-20,20)+(f*.2-x)*.10; y+=R.uniform(-22,22)-y*.06; pts.append((x,y))
        risco(c,pts,R.uniform(1.6,3.6),R.choice(['#46304f','#3a4a5e','#5a2a3a']),R.uniform(.35,.8))
    for i in range(5): risco(c,[(-88+f,-112-i*15+4*math.sin(i)),(-30+f,-120-i*16),(20+f,-112-i*15),(86+f,-122-i*14)],3,esc,.75)
    c.restore(); c.drawPath(q,P('#0d0712',st=9))
    # nariz: quase não tem
    for sx in(-1,1): c.drawPath(curva([(sx*7+f*1.2,58),(sx*17+f*1.2,74),(sx*8+f*1.2,82)]),P('#140a14'))
    risco(c,[(f*1.15-9,14),(f*1.25-13,40),(f*1.2-19,66)],3.5,esc)
    # olhos: buracos com um ponto de luz que não pisca
    for sx in(-1,1):
        ex_,ey_=sx*66*(1-.10*max(0,-sx*giro))+f,-2+sx*4; rx,ry=46*(1-.22*max(0,-sx*giro))*arreg,54*arreg
        o=curva([(ex_-rx,ey_+sx*5),(ex_-rx*.5,ey_-ry*.92),(ex_+rx*.42,ey_-ry*1.0),(ex_+rx*1.02,ey_-sx*6),(ex_+rx*.55,ey_+ry*.95),(ex_-rx*.4,ey_+ry*1.02)],True,.5)
        c.drawPath(o,P('#4a1420',st=17)); c.drawPath(o,P('#050208')); c.save(); c.clipPath(o,doAntiAlias=True); c.drawPath(o,P(sh=grad(ex_,ey_+16,rx*1.25,['#1c0a18','#070309','#000000'],[0,.55,1])))
        px,py=ex_+olhar[0]*rx*.42+ruido(tk*9,sx)*1.6,ey_+olhar[1]*ry*.4+4
        c.drawCircle(px,py,21*olho,P('#e8f2d8',a=.20,blur=10)); c.drawCircle(px,py,9.5*olho,P('#f4f7e4')); c.drawCircle(px+1,py+1,3.2*olho,P('#200a10')); c.restore(); c.drawPath(o,P('#0d0712',st=6))
        for i in range(6): a=(.35+i*.45); risco(c,[(ex_+math.cos(a)*rx*1.12,ey_+math.sin(a)*ry*1.12),(ex_+math.cos(a)*rx*1.35+R.uniform(-4,4),ey_+math.sin(a)*ry*1.32)],2.6,'#3b1a2a',.8)
        if pinga: # escorrido preto dos olhos
            for i in range(3):
                x=ex_-22+i*21+R.uniform(-5,5); L=R.uniform(50,150)*pinga; fio(c,[(x,ey_+ry*.8),(x+R.uniform(-5,5),ey_+ry*.8+L*.5),(x+R.uniform(-7,7),ey_+ry*.8+L)],5.5,'#0a0509')
    # boca: vai de orelha a orelha
    lx=124; sob=-26; cy=124; d=bo*150+16
    sup=lambda u:(lerp_(-lx+f*.5,lx+f*.5,u),cy+sob*(abs(2*u-1)**1.7)*1.7+14*math.sin(math.pi*u)+3*math.sin(u*23+seed))
    inf=lambda u:(lerp_(-lx+f*.5,lx+f*.5,u)*(1-.16*math.sin(math.pi*u)),cy+sob*(abs(2*u-1)**1.7)*1.7+(18+d)*math.sin(math.pi*u)**.72+3*math.sin(u*19+seed*2))
    U=[i/14 for i in range(15)]; m=curva([sup(u) for u in U]+[inf(u) for u in U[::-1][1:-1]],True,.5)
    c.drawPath(m,P('#5a1a26',st=20)); c.drawPath(m,P('#0a0206')); c.save(); c.clipPath(m,doAntiAlias=True)
    c.drawPath(m,P(sh=grad(f*.5,cy+d*.75,130,['#45101a','#1c060c','#050103'],[0,.5,1])))
    dentes(c,lambda u:(sup(u)[0],sup(u)[1]-5),inf,17,seed+3,.44 if bo>.2 else .62); dentes(c,lambda u:(inf(u)[0],inf(u)[1]+5),sup,15,seed+8,.36 if bo>.2 else .5,cima=False)
    if bo>.25:
        for i in range(4): x=lerp_(-70,70,(i+.5)/4)+f*.5+R.uniform(-12,12); y0=sup((x-f*.5+lx)/(2*lx))[1]+10; y1=inf((x-f*.5+lx)/(2*lx))[1]-8; sag=6*math.sin(tk*7+i); fio(c,[(x,y0),(x+sag*.3,(y0+y1)/2),(x+sag,y1)],2.6,C('#d8e4e6',.55))
    c.restore(); c.drawPath(m,P('#0d0712',st=6))
    for sx in(-1,1): # canto rasgado
        a=sup(0 if sx<0 else 1); [risco(c,[(a[0],a[1]),(a[0]+sx*R.uniform(8,20),a[1]-R.uniform(4,34))],3.4,'#4a1420') for _ in range(4)]
    # cabelo molhado grudado na cara
    if cabelo:
        cx=[]
        for i in range(17):
            u=i/16; x0=lerp_(-150,150,u); lado=-1 if u<.5 else 1; dist=abs(u-.5)*2; comp=lerp_(60,330,dist**1.1)*R.uniform(.75,1.25)
            sw=ruido(t*.8,i)*4; fio(c,[(x0*.35,-214),(x0*.82+f*.15,-168),(x0*1.03+f*.3*(1-dist)+lado*6,-90),(x0*1.0+f*.4*(1-dist)+R.uniform(-9,9)+sw*.4,-90+comp*.5),(x0*.96+f*.5*(1-dist)+R.uniform(-16,16)+sw,-90+comp)],R.uniform(8,17) if dist>.3 else R.uniform(4,8),cab)
        tinta(c,curva([(-152,-70),(-150,-140),(-104,-200),(0,-222),(104,-200),(150,-140),(152,-70),(118,-150),(40,-184),(-6,-150),(-40,-186),(-112,-150)],True,.45),cab,4)
        for i in range(7): x=-110+i*36; risco(c,[(x*.4,-212),(x*.86,-184),(x*1.02,-140)],3,'#6b7aa0',.55)
    c.restore()
def lerp_(a,b,t): return a+(b-a)*t
def dedos_longos(c,x,y,ang,s,t,n=5,seed=0,pele='#9fb0aa',comp=1.0,curv=0.,abre=1.0):
    """mão comprida demais. pulso em (x,y), dedos para -y"""
    R=rnd(seed); c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s); esc=mix(pele,'#1c1430',.55); tk=math.floor(t*12)/12
    pal=curva([(-34,30),(-44,-30),(-38,-84),(0,-98),(38,-84),(44,-30),(32,30)]); D=[]
    base=[(-40,-10,-62,.78),(-30,-78,-20,1.0),(-9,-92,-5,1.18),(14,-90,9,1.12),(34,-74,24,.92)][:n]
    for i,(bx,by,a,k) in enumerate(base):
        a=a*abre+ruido(tk*3,i+seed)*2.4; pts=[(bx,by)]; px,py=bx,by; an=math.radians(a-90)
        for j,L in enumerate((86,70,58)):
            an+=math.radians(curv*(18+10*j)*(1 if a>=0 else .55)+R.uniform(-5,5)); px+=math.cos(an)*L*k*comp; py+=math.sin(an)*L*k*comp; pts.append((px,py))
        D.append((pts,an))
    def ff(pts,k): # dedo com nó: grosso na junta, fino no meio
        q=[];w=[]
        for j in range(3):
            A,B=pts[j],pts[j+1]; g0=(15,14.5,13)[j]; g1=(14.5,13,8)[j]
            q+=[A,(lp(A[0],B[0],.5),lp(A[1],B[1],.5))]; w+=[g0,lp(g0,g1,.5)*.68]
        return fita(q+[pts[3]],[x+k for x in w+[8]])
    for pts,an in D: c.drawPath(ff(pts,7),P('#0d0712'))
    c.drawPath(pal,P('#0d0712',st=14)); c.drawPath(pal,P(pele))
    for pts,an in D:
        F=ff(pts,0); c.drawPath(F,P(pele)); c.save(); c.clipPath(F,doAntiAlias=True); c.drawPath(tr(F,skia.Matrix.Translate(11,3)),P(esc,a=.75))
        for j in(1,2):
            X,Y=pts[j]; c.drawCircle(X-4,Y-3,7,P('#ffffff',a=.16,blur=3))
            for z in(-5,0,5): A=pts[j-1]; dx,dy=X-A[0],Y-A[1]; m_=math.hypot(dx,dy); dx/=m_;dy/=m_; risco(c,[(X+dx*z-dy*10,Y+dy*z+dx*10),(X+dx*(z+2),Y+dy*(z+2)),(X+dx*z+dy*10,Y+dy*z-dx*10)],2.6,'#2a1a2c',.85)
        c.restore()
        X,Y=pts[-1]; dx,dy=math.cos(an),math.sin(an); u=skia.Path(); u.moveTo(X-dy*9,Y+dx*9); u.quadTo(X+dx*24-dy*7,Y+dy*24+dx*7,X+dx*50,Y+dy*50); u.quadTo(X+dx*20+dy*10,Y+dy*20-dx*10,X+dy*9,Y-dx*9); u.close(); c.drawPath(u,P('#0d0712',st=6)); c.drawPath(u,P(sh=glin(X,Y,X+dx*50,Y+dy*50,['#4a3238','#0a0509'])))
    for i in range(4): risco(c,[(-24+i*16,-76),(-20+i*13,-30),(-12+i*8,14)],3.5,esc,.8)
    c.restore()
