"""movimento.py - corpo que anda, corre, senta e balanca do jeito certo. Serve para qualquer motor 2D (so usa math).

Coordenadas: x cresce para a FRENTE do personagem, y cresce para BAIXO, chao em y=0, quadril em x=0.
Para virar o personagem para a esquerda, espelhe o desenho inteiro (scale(-1,1)); nunca troque sinal de junta.

    p = passada(f, jeito='normal')      # f = fase em ciclos (1 ciclo = 2 passos). f=0: calcanhar do pe de PERTO toca o chao
    p['perto']['quadril'|'joelho'|'tornozelo'|'pe'|'dedo'], p['longe'][...]          pernas
    p['perto']['ombro'|'cotovelo'|'punho'|'mao']                                       bracos (mao = angulo)
    p['tronco'] (graus, + = inclina para a frente), p['pescoco'] (x,y), p['cabeca'] (graus)
    avanco(f, jeito) = quanto o chao anda, em px, para o pe NAO escorregar
"""
import math
from functools import lru_cache
PI2=2*math.pi
# medidas do boneco dos videos de saude, em px (troque pelas do seu boneco)
CORPO=dict(coxa=246,canela=238,torn=84,calc=-44,bola=66,ponta=134,braco=140,ante=142,tronco=300,pesc=372)
# passo = distancia de um ciclo inteiro / comprimento da perna; apoio = fracao do ciclo com o pe no chao (<.5 = corrida)
JEITOS=dict(
 normal   =dict(ciclo=1.00,passo=1.22,apoio=.60,sobe=.046,baixo=.07,bate=-20,sai=46,folga=.030,agacha=0,  incl=3, ba=27,bm=-3,cot=(12,40),cab=1.,ritmo='12 quadros por passo'),
 passeio  =dict(ciclo=1.33,passo=1.00,apoio=.62,sobe=.036,baixo=.07,bate=-16,sai=40,folga=.024,agacha=0,  incl=0, ba=20,bm=-3, cot=(10,28),cab=1.,ritmo='16 quadros por passo'),
 apressado=dict(ciclo=.75, passo=1.34,apoio=.57,sobe=.054,baixo=.07,bate=-24,sai=54,folga=.040,agacha=0,  incl=8, ba=34,bm=-4, cot=(38,78),cab=1.,ritmo='9 quadros por passo'),
 cansado  =dict(ciclo=1.60,passo=.72, apoio=.66,sobe=.030,baixo=.09,bate=-6, sai=28,folga=.012,agacha=.02,incl=13,ba=10,bm=8, cot=(6,14), cab=1.6,ritmo='19 quadros por passo'),
 alegre   =dict(ciclo=.92, passo=1.10,apoio=.56,sobe=.085,baixo=.08,bate=-24,sai=56,folga=.075,agacha=0,  incl=-2,ba=38,bm=0, cot=(16,58),cab=1.5,ritmo='11 quadros por passo'),
 sorrateiro=dict(ciclo=2.0,passo=.92, apoio=.64,sobe=.030,baixo=.10,bate=8,  sai=44,folga=.110,agacha=.10,incl=16,ba=17,bm=30,cot=(80,92),cab=.6,ritmo='24 quadros por passo'),
 idoso    =dict(ciclo=1.50,passo=.62, apoio=.68,sobe=.020,baixo=.08,bate=-5, sai=22,folga=.010,agacha=.035,incl=15,ba=8,bm=10,cot=(24,34),cab=1.,ritmo='18 quadros por passo'),
 corrida  =dict(ciclo=.66, passo=2.10,apoio=.36,sobe=.090,baixo=.17,bate=-8, sai=62,folga=.150,agacha=.03,incl=13,ba=46,bm=4, cot=(78,104),cab=.7,ritmo='8 quadros por passo'),
)
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def lerp(a,b,t): return a+(b-a)*t
def sm(x): x=cl(x); return x*x*(3-2*x)
def smm(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def gira(x,y,g): a=math.radians(g); return x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)
# ---------- duas juntas com o lado certo: o erro do "curupira" nasce de escolher o sinal no olho
def _ik(a,b,l1,l2,s):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=cl(math.hypot(dx,dy),abs(l1-l2)+1e-3,(l1+l2)*.9995); an=math.atan2(dy,dx); q=math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)); return a[0]+l1*math.cos(an+s*q),a[1]+l1*math.sin(an+s*q)
def joelho(quadril,tornozelo,coxa,canela,frente=1): 
    """de perfil: joelho SEMPRE aponta para a frente"""
    return _ik(quadril,tornozelo,coxa,canela,-frente)
def cotovelo(ombro,punho,braco,ante,frente=1): 
    """de perfil: cotovelo SEMPRE aponta para tras; a mao vem para a frente"""
    return _ik(ombro,punho,braco,ante,frente)
def flexao(a,b,c):
    """graus de dobra na junta b, com sinal. De perfil olhando para +x: joelho certo > 0, cotovelo certo < 0"""
    u=(b[0]-a[0],b[1]-a[1]); v=(c[0]-b[0],c[1]-b[1]); return math.degrees(math.atan2(u[0]*v[1]-u[1]*v[0],u[0]*v[0]+u[1]*v[1]))
# ---------- pe: calcanhar bate, chapa, rola na bola, solta a ponta
def _pe(p,j,k):
    """p = fase do pe (0 = calcanhar toca). devolve tornozelo no referencial do quadril, angulo do pe, dobra dos dedos"""
    L=k['coxa']+k['canela']; S=j['passo']*L; ap=j['apoio']; h=k['torn']; p%=1.
    ini=S*ap*.5-(k['bola']-k['calc'])*.18                                    # onde o calcanhar pousa, a frente do quadril
    def apoio(q):
        base=ini-S*q; t1=min(.12,ap*.25); t2=ap*.62
        if q<t1: g=j['bate']*(1-sm(q/t1)); piv=(k['calc'],h); X=base; dedo=0
        if q<t1:
            if g>0: piv=(k['bola'],h); X=base+k['bola']-k['calc']
        elif q<t2: g=0; piv=(k['calc'],h); X=base; dedo=0
        else: g=j['sai']*((q-t2)/(ap-t2))**j.get('rola',1.6); piv=(k['bola'],h); X=base+k['bola']-k['calc']; dedo=min(g,j['sai']*.9)
        rx,ry=gira(*piv,g); return X-rx,-ry,g,dedo
    if p<ap: return apoio(p)
    u=(p-ap)/(1-ap); x0,y0,g0,d0=apoio(ap); x1,y1,g1,_=apoio(0.); x0+=S*ap; x1+=S          # no chao: sai de x0, chega em x1
    e=smm(u)*.75+sm(u)*.25; x=lerp(x0,x1,e)-S*p
    g=lerp(g0,j['bate']*.35 if j['bate']<0 else 4,sm(u/.62)) if u<.62 else lerp(j['bate']*.35 if j['bate']<0 else 4,g1,sm((u-.62)/.38)); dedo=d0*(1-sm(u/.35))
    baixo=max(gira(k['calc'],h,g)[1],gira(k['bola'],h,g)[1],gira(k['ponta'],h,g-dedo)[1]-0)           # ponto mais baixo do pe
    livre=j['folga']*L*math.sin(math.pi*u)**1.2; alvo=-(baixo+livre); ini_=y0; w=sm(u/.18); y=lerp(ini_,alvo,w) if u<.18 else alvo; w=sm((1-u)/.12); y=lerp(y1,y,w)
    return x,y,g,dedo
def _bob(f,j,L): return -j['sobe']*L*.5*(1-math.cos(2*PI2*(f-j['baixo'])))
@lru_cache(None)
def _altura(jn,kt):
    """quadril o mais alto que as duas pernas alcancam: perna quase reta no apoio, sem esticar alem do osso"""
    j=JEITOS[jn]; k=dict(kt); L=k['coxa']+k['canela']; lo,hi=.3*L,1.4*L
    def ok(H):
        for i in range(120):
            f=i/120; x,y,_,_=_pe(f,j,k); qx=j_qx(f,j,L); 
            if math.hypot(x-qx,y-(-H+_bob(f,j,L)))>L*.996 and f<j['apoio']+.02: return False
        return True
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(m,hi) if ok(m) else (lo,m)
    return lo-j['agacha']*L
def j_qx(f,j,L): return .020*L*math.cos(PI2*f)*min(1.4,j['passo'])        # bacia gira: o quadril da perna da frente vai junto
def avanco(f,jeito='normal',corpo=CORPO): return JEITOS[jeito]['passo']*(corpo['coxa']+corpo['canela'])*f
def ciclo(jeito='normal'): return JEITOS[jeito]['ciclo']
# ---------- a pose e uma lista de numeros; monta() transforma em juntas. Por isso da para misturar duas poses sem quebrar osso
def _passada(f,jeito='normal',k=CORPO,energia=1.):
    j=JEITOS[jeito]; L=k['coxa']+k['canela']; H=_altura(jeito,tuple(sorted(k.items()))); b=_bob(f,j,L)
    P=dict(hx=0.,hy=-H+b,tr=j['incl']+1.6*math.sin(2*PI2*(f-j['baixo'])-.6)*(1 if j['apoio']>.5 else 1.8),cab=j['cab']*1.5*math.sin(2*PI2*(f-j['baixo'])-1.5)+(j['incl']*.35 if j['cab']>1.55 else 0))
    for nome,fa in(('perto',f),('longe',f+.5)):
        x,y,g,d=_pe(fa,j,k); c1=-math.cos(PI2*(fa-.015)); c2=-math.cos(PI2*(fa-.075)); c3=math.sin(PI2*(fa-.10))   # braco oposto a perna; cotovelo e mao chegam atrasados
        P[nome]=dict(x=x,y=y,pe=g,dedo=d,qx=j_qx(fa,j,L),ox=.022*L*c1,sh=j['bm']+j['ba']*energia*c1+P['tr']*.35,el=lerp(j['cot'][0],j['cot'][1],.5+.5*c2),mao=10*c3*min(1,j['ba']/20),fase=fa%1,apoiado=(fa%1)<j['apoio'])
    return P
def _parado(k=CORPO,resp=0.):
    L=k['coxa']+k['canela']; lado=lambda x,sh:dict(x=x,y=-k['torn'],pe=0.,dedo=0.,qx=x*.25,ox=0.,sh=sh+resp*.8,el=16.+resp,mao=0.,fase=.3,apoiado=True)
    return dict(hx=0.,hy=-k['torn']-L*.992-resp*1.5,tr=1.+resp*.4,cab=0.,perto=lado(-14.,-1.),longe=lado(26.,4.))
def _agachado(u,k=CORPO,fundo=.60,bracos=True):
    """agachamento (e o meio de sentar): quadril vai para TRAS e para baixo, tronco inclina para o peso ficar em cima do pe"""
    P=_parado(k); L=k['coxa']+k['canela']; u=cl(u,-.1,1.1); P['hx']=-.46*L*u*(1-.12*u); P['hy']+=fundo*L*.86*u**1.15 if u>0 else 0; P['tr']=1+37*sm(u)
    for n in('perto','longe'): P[n]['sh']=lerp(P[n]['sh'],88 if bracos else 34,sm(u))+P['tr']*.0; P[n]['el']=lerp(16,10 if bracos else 40,sm(u))
    P['cab']=-20*sm(u); return P
def _sentado(k=CORPO,assento=330):
    """assento = altura da cadeira do chao, em px"""
    P=_parado(k); y=-assento; dy=(-k['torn']-k['canela']*.99)-y; P['hy']=y; P['hx']=-math.sqrt(max(1,(k['coxa']*.985)**2-dy*dy)); P['tr']=-3; P['cab']=2
    for n in('perto','longe'): P[n]['sh']=26; P[n]['el']=48
    return P
def mistura(A,B,u):
    f=lambda a,b:{q:(f(a[q],b[q]) if isinstance(a[q],dict) else (a[q] if isinstance(a[q],bool) else lerp(a[q],b[q],u))) for q in a}
    return f(A,B)
def monta(P,corpo=CORPO):
    k=corpo; tr=P['tr']; hx,hy=P['hx'],P['hy']; cx,cy=gira(0,-k['tronco'],tr); px,py=gira(0,-k['pesc'],tr); out=dict(quadril=(hx,hy),tronco=tr,cabeca=P['cab'],pescoco=(hx+px,hy+py))
    for n in('perto','longe'):
        d=P[n]; q=(hx+d['qx'],hy); t=(d['x'],d['y']); kn=joelho(q,t,k['coxa'],k['canela']); o=(hx+cx+d['ox'],hy+cy); a1=math.radians(90-d['sh']); a2=math.radians(90-d['sh']-max(2,d['el'])); ct=(o[0]+k['braco']*math.cos(a1),o[1]+k['braco']*math.sin(a1)); pu=(ct[0]+k['ante']*math.cos(a2),ct[1]+k['ante']*math.sin(a2))
        out[n]=dict(quadril=q,joelho=kn,tornozelo=t,pe=d['pe'],dedo=d['dedo'],ombro=o,cotovelo=ct,punho=pu,mao=math.degrees(a2)+d['mao'],apoiado=d['apoiado'],fase=d['fase'])
    return out
def passada(f,jeito='normal',corpo=CORPO,energia=1.): return monta(_passada(f,jeito,corpo,energia),corpo)
def parado(t=0.,corpo=CORPO): return monta(_parado(corpo,math.sin(PI2*t/3.2)),corpo)
def _freia(f0,u,jeito='normal',k=CORPO,t=0.):
    u=cl(u); A=_passada(f0,jeito,k); B=_parado(k,math.sin(PI2*t/3.2)*sm((u-.6)/.4)); s=sm(u); P=mistura(A,B,s)
    ap,so=('perto','longe') if A['perto']['apoiado'] and (not A['longe']['apoiado'] or A['perto']['x']>A['longe']['x']) else ('longe','perto')
    B[ap]['x'],B[so]['x']=-14.,26.; r=1-(1-u)**2
    P[ap].update(x=lerp(A[ap]['x'],B[ap]['x'],r),y=lerp(A[ap]['y'],B[ap]['y'],sm(u/.25)),pe=lerp(A[ap]['pe'],0,sm(u/.25)))
    w=sm((u-.05)/.80); P[so].update(x=lerp(A[so]['x'],B[so]['x'],w),y=lerp(A[so]['y'],B[so]['y'],w)-34*math.sin(math.pi*w)*(1-.3*w),pe=lerp(A[so]['pe'],0,w)-8*math.sin(math.pi*w),dedo=lerp(A[so]['dedo'],0,sm(w/.25)))
    P['tr']-=5*math.sin(math.pi*u)*(1-u*.5); return P
def freia(f0,u,jeito='normal',corpo=CORPO,t=0.):
    """para de andar. f0 = logo depois de um pe tocar o chao (n+.10 ou n+.60): esse pe freia, o outro chega do lado, o tronco balanca e assenta.
    u 0..1 em cerca de .45 s. O chao anda mais freia_dist(f0,u)*escala. NUNCA congele a pessoa no meio do passo"""
    return monta(_freia(f0,u,jeito,corpo,t),corpo)
def freia_dist(f0,u,jeito='normal',corpo=CORPO):
    A=_passada(f0,jeito,corpo); x=max(A[n]['x'] for n in('perto','longe') if A[n]['apoiado']); return (x+14)*(1-(1-cl(u))**2)
def _arranca(u,f,jeito='normal',k=CORPO):
    P=mistura(_parado(k),_passada(f,jeito,k),sm(u)); P['tr']+=5*math.sin(math.pi*cl(u)); return P
def arranca(u,f,jeito='normal',corpo=CORPO):
    """sai do lugar: o tronco cai para a frente antes do pe sair. comece com f = n+.70 e u 0..1 em cerca de .35 s"""
    return monta(_arranca(u,f,jeito,corpo),corpo)
def agacha(u,corpo=CORPO,fundo=.60): return monta(_agachado(u,corpo,fundo),corpo)
def senta(u,assento=330,corpo=CORPO):
    """u 0 em pe, 1 sentado. Para LEVANTAR use 1-u: o tronco vai para a frente ANTES de o quadril subir (peso em cima do pe)"""
    u=cl(u); A,B=_parado(corpo),_sentado(corpo,assento); P=mistura(A,B,u); P['hx']=lerp(A['hx'],B['hx'],math.sin(u*math.pi/2)); P['hy']=lerp(A['hy'],B['hy'],1-math.cos(u*math.pi/2)); P['tr']+=40*math.sin(math.pi*u**1.25); P['cab']-=16*math.sin(math.pi*u**1.25)
    for n in('perto','longe'): P[n]['sh']+=26*math.sin(math.pi*u)
    return monta(P,corpo)
def pula(t,alt=150,corpo=CORPO,g=2600.,bracos=(150,150)):
    """pulo no lugar: agacha (antecipa), estica e sai na ponta do pe, voa em parabola, cai amassando e assenta. devolve (pose, altura, duracao)"""
    v=math.sqrt(2*g*alt); voo=2*v/g; a,b=.34,.12; c=voo; d=.42; S=_parado(corpo); Q=_agachado(1,corpo,.36,False)
    for n in('perto','longe'): Q[n]['sh']=-46; Q[n]['el']=14
    E=_parado(corpo); E['tr']=2
    for n,bz in zip(('perto','longe'),bracos): E[n].update(sh=bz,el=16,pe=52.,dedo=0.)   # visto de 3/4, bracos=(-125,125) abre em Y e nao tapa o rosto
    h=0.
    if t<a: P=mistura(S,Q,sm(t/a))
    elif t<a+b:
        P=mistura(Q,E,sm((t-a)/b)); q=52*sm((t-a)/b)
        for n in('perto','longe'): rx,ry=gira(corpo['bola'],corpo['torn'],q); P[n]['pe']=q; P[n]['dedo']=q; P[n]['y']=-ry; P[n]['x']=S[n]['x']+corpo['bola']-rx
        P['hy']-=(-P['perto']['y']-corpo['torn'])*.8
    elif t<a+b+c:
        w=t-a-b; h=v*w-g*w*w/2; u=w/c; P=mistura(E,Q,.30*math.sin(math.pi*u)+.25*sm((u-.6)/.4)); 
        for n in('perto','longe'): P[n]['pe']=lerp(52,6,sm(u)); P[n]['dedo']=0; P[n]['y']=-corpo['torn']-40*math.sin(math.pi*u); P[n]['sh']=lerp(E[n]['sh'],E[n]['sh']*.4,sm(u))
    else: w=t-a-b-c; P=mistura(S,_agachado(1,corpo,.34,False),math.exp(-7*w)*math.cos(9*w)*sm(w/.05)); P['hy']=max(P['hy'],S['hy'])
    return monta(P,corpo),h,a+b+c+d
# ---------- mola: o que e solto chega depois e balanca (cabelo, barriga, mochila, orelha, rabo)
class Mola:
    """segunda ordem. f = velocidade (Hz), z = freio (1 nao passa do ponto, .3 a .6 balanca), r = antecipacao (<0 vai para tras antes)"""
    def __init__(s,x0=0.,f=2.5,z=.5,r=0.): w=PI2*f; s.k1=z/(math.pi*f); s.k2=1/w**2; s.k3=r*z/w; s.x=s.y=x0; s.v=0.
    def passo(s,x,dt):
        xd=(x-s.x)/dt; s.x=x; k2=max(s.k2,1.1*(dt*dt/4+dt*s.k1/2)); s.y+=dt*s.v; s.v+=dt*(x+s.k3*xd-s.y-s.k1*s.v)/k2; return s.y
def atraso(alvo,t,f=2.5,z=.5,r=0.,fps=48,mem=2.0):
    """a mesma mola para quem desenha por tempo t e nao quadro a quadro: refaz os ultimos `mem` segundos. alvo = funcao(t)"""
    t0=max(0,t-mem); m=Mola(alvo(t0),f,z,r); n=int(round((t-t0)*fps)); y=m.y
    for i in range(1,n+1): y=m.passo(alvo(t0+i/fps),1/fps)
    return y
def gesto(t,t0,dur,ant=.16,pas=.08):
    """0 -> 1 com antecipacao (vai um pouco para tras), acelera, passa do ponto e assenta. Use em todo gesto que tem intencao"""
    u=(t-t0)/dur
    if u<=0: return 0.
    if u>=1: return 1.
    if u<.24: return -ant*sm(u/.24)
    if u<.68: return lerp(-ant,1+pas,sm((u-.24)/.44))
    return lerp(1+pas,1.,sm((u-.68)/.32))
def arco(a,b,u,alt=.18):
    """caminho curvo entre dois pontos; alt = barriga do arco (fracao da distancia, + = por cima)"""
    x,y=lerp(a[0],b[0],u),lerp(a[1],b[1],u); d=math.hypot(b[0]-a[0],b[1]-a[1]); return x,y-4*alt*d*u*(1-u)
