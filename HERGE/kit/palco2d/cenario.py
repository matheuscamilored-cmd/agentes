from gente import *
def fogo(c,x,y,r,k,cor,seed=0,n=26):
    """estouro de fogos, k 0..1"""
    if k<=0 or k>=1: return
    R=rnd(seed); e=1-(1-k)**3; a=(1-k)**.7
    brilho(c,x,y,r*1.5*(.4+e),cor,.55*a)
    for i in range(n):
        an=i/n*6.283+R.uniform(-.1,.1); v=R.uniform(.55,1); d=r*e*v; d0=r*max(0,e-.22)*v; g=r*.35*k*k
        c.drawLine(x+math.cos(an)*d0,y+math.sin(an)*d0+g*.7,x+math.cos(an)*d,y+math.sin(an)*d+g,P(mix(cor,'#ffffff',.35),st=lp(7,2,k),a=a)); c.drawCircle(x+math.cos(an)*d,y+math.sin(an)*d+g,lp(6,2,k),P('#ffffff',a=a))
CORES_F=['#ff5a6e','#ffc14d','#6ad7ff','#b58bff','#7dffb0']
def lista_fogos(t0,t1,seed,dt=.55,area=(0,0,1080,700),r=(120,240)):
    R=rnd(seed); L=[]; t=t0
    while t<t1: L.append((t,R.uniform(area[0],area[2]),R.uniform(area[1],area[3]),R.uniform(*r),R.choice(CORES_F),R.randint(0,999))); t+=dt*R.uniform(.5,1.5)
    return L
def solta(c,L,t,dur=1.5):
    for a,x,y,r,cor,s in L:
        if a<=t<a+dur: fogo(c,x,y,r,(t-a)/dur,cor,s)
def clarao(L,t,dur=.9):
    """cor e força do clarão dos fogos que entra pela janela"""
    b=(0,'#6ad7ff')
    for a,x,y,r,cor,s in L:
        if a<=t<a+dur: f=(1-(t-a)/dur)**1.6; b=max(b,(f,cor))
    return b
def taca(c,x,y,s=1.,cheia=1,rot=0,liq='#ffd06a'):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    q=skia.Path(); q.moveTo(-26,-150); q.cubicTo(-28,-70,-24,-30,-5,-20); q.lineTo(-4,40); q.lineTo(-30,52); q.lineTo(30,52); q.lineTo(4,40); q.lineTo(5,-20); q.cubicTo(24,-30,28,-70,26,-150); q.close()
    c.drawPath(q,P('#dfeaff',a=.32))
    if cheia: c.save(); c.clipPath(q); c.drawRect(skia.Rect.MakeLTRB(-40,-150+(1-cheia)*110+22,40,-22),P(liq,a=.92)); [c.drawCircle(-10+i*9,-60-((i*37)%60),3.4,P('#fff6d8')) for i in range(4)]; c.restore()
    c.drawPath(q,P(INK,st=7)); c.drawLine(-17,-130,-15,-70,P('#ffffff',st=6,a=.8)); c.restore()
def quadro(c,x,y,w,h,cor='#8a5a34',fn=None,rot=0):
    c.save(); c.translate(x+w/2,y+h/2); c.rotate(rot); c.translate(-w/2,-h/2)
    tinta(c,rr(-18,-18,w+36,h+36,8),cor,8,som=rr(w*.6,-18,w,h+60,0)); c.save(); c.clipRect(skia.Rect.MakeWH(w,h)); c.drawRect(skia.Rect.MakeWH(w,h),P('#d8c6a2')); 
    if fn: fn(c,w,h)
    c.restore(); c.drawRect(skia.Rect.MakeWH(w,h),P(INK,st=6)); c.restore()
def tapume(c,x0,y0,x1,y1,cor,n=6): 
    c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),P(cor)); d=mix(cor,INK,.35)
    for i in range(1,n): X=lp(x0,x1,i/n); c.drawLine(X,y0,X,y1,P(d,st=4))
def janela(c,x,y,w,h,ceu=None,cort='#7a3b5e'):
    tinta(c,rr(x-22,y-22,w+44,h+44,8),'#cfa98a',9); c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P(sh=glin(x,y,x,y+h,['#140c38','#3b2a78','#7a4a90'])))
    R=rnd(5)
    for i in range(16): c.drawCircle(x+R.random()*w,y+R.random()*h*.6,R.uniform(1.5,3.5),P('#fff',a=.7))
    bx=x
    while bx<x+w: bw=R.uniform(40,80); bh=R.uniform(60,h*.36); c.drawRect(skia.Rect.MakeXYWH(bx,y+h-bh,bw,bh),P('#1b1240')); [c.drawRect(skia.Rect.MakeXYWH(bx+8+j*18,y+h-bh+12+k*24,8,11),P('#ffcf70',a=.9)) for j in range(int(bw//20)) for k in range(int(bh//26)) if R.random()<.4]; bx+=bw+4
    if ceu: ceu(c)
    c.restore(); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P(INK,st=8)); c.drawLine(x+w/2,y,x+w/2,y+h,P(INK,st=20)); c.drawLine(x+w/2,y,x+w/2,y+h,P('#cfa98a',st=9)); c.drawLine(x,y+h*.45,x+w,y+h*.45,P(INK,st=20)); c.drawLine(x,y+h*.45,x+w,y+h*.45,P('#cfa98a',st=9))
    if cort:
        for sx,X in((1,x-60),(-1,x+w+60)):
            q=curva([(X,y-60),(X+sx*150,y-60),(X+sx*130,y+h*.4),(X+sx*70,y+h*.72),(X+sx*96,y+h+90),(X,y+h+90)],True,.25); tinta(c,q,cort,9,som=curva([(X+sx*70,y-60),(X+sx*160,y-60),(X+sx*140,y+h*.4),(X+sx*60,y+h*.7),(X+sx*110,y+h+100),(X+sx*50,y+h+100)],True,.25))
            for i in(1,2): risco(c,[(X+sx*i*38,y-50),(X+sx*i*34,y+h*.4),(X+sx*i*22,y+h*.74),(X+sx*i*30,y+h+80)],5,mix(cort,INK,.45))
        tinta(c,rr(x-110,y-86,w+220,26,12),'#5a3a2a',7)
def parede(c,cor1,cor2,ychao=1240,chao='#5b3a4e',papel=True,W_=1500,x0=-210):
    c.drawRect(skia.Rect.MakeXYWH(x0,-400,W_,ychao+400),P(sh=glin(0,0,0,ychao,[cor1,cor2])))
    if papel:
        d=mix(cor1,INK,.14)
        for i in range(int(W_//90)):
            X=x0+i*90+20; c.drawLine(X,-400,X,ychao,P(d,st=5,a=.55))
            for j in range(16): Y=-300+j*110+(55 if i%2 else 0); c.drawPath(curva([(X+45,Y-16),(X+57,Y),(X+45,Y+16),(X+33,Y)],True,.4),P(d,a=.5))
    c.drawRect(skia.Rect.MakeXYWH(x0,ychao,W_,1100),P(sh=glin(0,ychao,0,ychao+800,[chao,mix(chao,INK,.5)])))
    for i in range(7): Y=ychao+30+i*i*17; c.drawLine(x0,Y,x0+W_,Y,P(mix(chao,INK,.45),st=5))
    for i in range(-12,24): c.drawLine(540+(i-5.5)*95,ychao,540+(i-5.5)*300,ychao+900,P(mix(chao,INK,.4),st=4,a=.6))
    tinta(c,skia.Path().addRect(skia.Rect.MakeXYWH(x0-20,ychao-44,W_+40,46)) or rr(x0-20,ychao-44,W_+40,46,0),mix(cor2,'#ffffff',.18),7)
def luz_teto(c,x,y,cor='#ffcf7a',acesa=1.):
    c.drawLine(x,-400,x,y-90,P(INK,st=8)); tinta(c,curva([(x-24,y-92),(x+24,y-92),(x+104,y),(x-104,y)],True,.2),'#d86a4a',8); c.drawPath(oval(x,y,96,18),P(mix('#3a2a40',cor,acesa))); c.drawPath(oval(x,y,96,18),P(INK,st=7))
    if acesa: brilho(c,x,y+10,620,cor,.62*acesa)
def corredor(c,cor='#4a3a72',fim=True):
    """corredor em perspectiva com porta no fundo; ponto de fuga (540,820)"""
    vx,vy=540,800; f=.17; X0,X1,Y0,Y1=-300,1380,-500,2350
    p=lambda x,y,k:(vx+(x-vx)*k,vy+(y-vy)*k)
    A=[p(X0,Y0,f),p(X1,Y0,f),p(X1,Y1,f),p(X0,Y1,f)]; B=[(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)]
    c.drawPath(poli([B[0],B[1],A[1],A[0]]),P(sh=glin(0,0,0,A[0][1],[mix(cor,INK,.35),mix(cor,INK,.75)])))
    c.drawPath(poli([B[0],A[0],A[3],B[3]]),P(sh=glin(0,0,A[0][0],0,[cor,mix(cor,INK,.72)]))); c.drawPath(poli([B[1],A[1],A[2],B[2]]),P(sh=glin(1080,0,A[1][0],0,[mix(cor,INK,.2),mix(cor,INK,.8)])))
    ch='#6a4458'; c.drawPath(poli([B[3],A[3],A[2],B[2]]),P(sh=glin(0,1920,0,A[3][1],[ch,mix(ch,INK,.8)])))
    for i in range(-6,14): x=540+(i-3.5)*170; a=p(x,Y1,f); c.drawLine(x,Y1,a[0],a[1],P(mix(ch,INK,.5),st=5))
    k=1.
    while k>f: a,b=p(X0,Y1,k),p(X1,Y1,k); c.drawLine(a[0],a[1],b[0],b[1],P(mix(ch,INK,.5),st=max(2,6*k))); k*=.86
    for a,b in zip(A,B): c.drawLine(*a,*b,P(INK,st=8))
    c.drawPath(poli(A),P(mix(cor,INK,.7))); c.drawPath(poli(A),P(INK,st=6))
    for sx,xx in((-1,X0),(1,X1)): # portas laterais
        for k0,k1 in((.78,.55),(.42,.31)):
            q=[p(xx,-60,k0),p(xx,-60,k1),p(xx,Y1,k1),p(xx,Y1,k0)]; tinta(c,poli(q),mix('#7a4a3a',INK,.25+.5*(1-k0)),8); m=p(xx,1150,lp(k0,k1,.85)); c.drawCircle(m[0]-sx*6,m[1],11*k0,P('#e0b050')); c.drawCircle(m[0]-sx*6,m[1],11*k0,P(INK,st=5))
    if fim: q=poli([p(120,-150,f),p(960,-150,f),p(960,Y1,f),p(120,Y1,f)]); c.drawPath(q,P('#05030c')); c.drawPath(q,P(INK,st=6))
def pe(c,x,y,s,p='#8fa6a2',ang=0,lado=1,molh=1):
    """pezinho descalço de frente, ponta para baixo"""
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s*lado,s); esc=mix(p,'#1c1430',.5)
    q=curva([(-30,-260),(32,-260),(34,-150),(44,-60),(66,10),(58,50),(0,62),(-52,44),(-50,-10),(-36,-80),(-34,-160)],True,.45); tinta(c,q,p,9,som=curva([(6,-270),(60,-270),(90,60),(20,70),(26,-60)]),somc=esc)
    for i,(dx,r) in enumerate(((-42,19),(-20,15),(0,14),(19,13),(40,12))):
        yy=54-abs(i-1.5)*5; tinta(c,oval(dx*1.1,yy,r,r*1.25),p,7); tinta(c,oval(dx*1.1,yy+r*.55,r*.62,r*.6),'#1a1018',4)
    for i in range(4): risco(c,[(-14+i*11,-70),(-20+i*13,-20),(-26+i*17,22)],3,esc,.7)
    risco(c,[(-20,-240),(-8,-170),(-16,-110)],3,'#46305f',.7); risco(c,[(12,-230),(20,-170),(10,-120)],3,'#3a4a5e',.7)
    if molh: [c.drawPath(oval(dx,dy,5,9),P('#dff2ff',a=.8)) for dx,dy in((-18,-140),(20,-60),(-30,-10),(8,-200))]
    c.restore()
def poca(c,x,y,rx,ry,cor='#9fc7ff',a=.34):
    q=curva([(x-rx,y),(x-rx*.5,y-ry*.9),(x+rx*.3,y-ry),(x+rx,y-ry*.1),(x+rx*.6,y+ry*.8),(x-rx*.2,y+ry)],True,.5); c.drawPath(q,P(cor,a=a)); risco(c,[(x-rx*.5,y-ry*.3),(x,y-ry*.55),(x+rx*.4,y-ry*.4)],3.5,'#ffffff',a*1.6)
def pegada(c,x,y,s,ang,lado=1,a=.5):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s*lado,s*.62); g=P('#a9d2ff',a=a); c.drawPath(curva([(-18,-20),(10,-36),(30,-12),(18,20),(16,52),(-6,66),(-18,46),(-10,14)],True,.5),g)
    for i,(dx,r) in enumerate(((-16,11),(2,8),(14,7),(25,6),(34,5))): c.drawPath(oval(dx,-54+i*5,r,r*1.2),g)
    c.restore()
