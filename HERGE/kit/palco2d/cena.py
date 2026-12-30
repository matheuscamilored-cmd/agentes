"""Base comum dos episódios: from cena import *; X=Ep(__file__)"""
import json,os
from cenario import *; from sinistro import *
from gente import *
CB='#ff3b46'; NOITE='#2f2a6e'; CEL='#cfe6ff'
L_=lp
def escurece(c,k=1.,cor=NOITE):
    if k>0: tela(c,mix('#ffffff',cor,k),bm=BM.kMultiply)
def caixa_g(x,y,s,k): z=560 if abs(k.get('lean',0))<4 else 760; return (x-z*s,y-640*s,x+z*s,y+(1180 if k.get('pernas') else 660)*s)
def G(c,p,x,y,s,t,rim=None,mult=None,esc=0,sil=None,desf=0,alpha=1.,escc='#0a0620',**k):
    f=lambda q: gente(q,p,x,y,s,t,**k)
    if rim or mult is not None or esc or sil or desf or alpha<1: figura(c,f,rim=rim or (),mult=mult,escuro=esc,escc=escc,silhueta=sil,desf=desf,alpha=alpha,caixa=caixa_g(x,y,s,k))
    else: f(c)
def FIG(c,f,rim=(),esc=0,escc='#0a0620',**k): figura(c,f,rim=rim,escuro=esc,escc=escc,**k)
def num(c,s,x,y,tam,col='#fff3e2',ink=INK,wi=None,f='LilitaOne',a=1,rot=0): texto(c,s,x,y,tam,col,f,ink=ink,wi=wi or tam*.16,a=a,rot=rot)
class Ep:
    def __init__(s,arq,cores={},y=1570,extra=1.3):
        s.D=os.path.dirname(os.path.abspath(arq)); s.L=json.load(open(s.D+'/linha.json')); s.I={i['id']:i for i in s.L['itens']}; s.DUR=s.L['total']+extra; s.B=blocos(s.L['itens'],4,24); s.CO={'nar':'#ffb347',**cores}; s.y=y; s.sem=[]
    def fala(s,id_,t):
        if id_ not in s.I: return 0
        i=s.I[id_]; k=int((t-i['t0'])*24); e=i['env']; return min(1,e[k]*1.25) if 0<=k<len(e) else 0
    def falaq(s,q,t): return max([s.fala(i,t) for i,v in s.I.items() if v['q']==q and v['t0']<=t<=v['t1']] or [0])
    def pal(s,id_,n=0): i=s.I[id_]; return i['t0']+i['w'][n][1]
    def ini(s,i): return s.I[i]['t0']
    def fim(s,i): return s.I[i]['t1']
    def quadro(s,cenas,c,t,fi):
        i=max(k for k in range(len(cenas)) if cenas[k][0]<=t+1e-6); t0,f=cenas[i]; c.clear(0xff05030f); n=c.save(); f(c,t,t-t0); c.restoreToCount(n); grao(c,fi)
        if not any(a<=t<b for a,b in s.sem): legenda(c,s.B,t,cores=s.CO,y=s.y)
# ---------- peças comuns
def celular(c,x,y,s,fn,rot=0,fundo_=('#1a1c3a','#0f1028'),brilha=1.,mao_=None,mp=(-352,410)):
    """celular em pé, tela 560x1080 com origem no canto de cima da tela"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); tinta(c,rr(-312,-572,624,1144,74),'#1b1428',13); tinta(c,rr(302,-250,16,120,6),'#2c2240',5)
    c.save(); c.clipPath(rr(-280,-540,560,1080,50),doAntiAlias=True); c.translate(-280,-540); c.drawRect(skia.Rect.MakeWH(560,1080),P(sh=glin(0,0,0,1080,list(fundo_)))); fn(c); c.restore(); c.drawPath(rr(-280,-540,560,1080,50),P(INK,st=6)); tinta(c,rr(-80,-522,160,30,15),'#0c0818',0)
    if mao_: mao(c,mp[0],mp[1],24,mao_,'segura',2.1,-1)
    c.restore()
def balao(c,x,y,w,h,cor='#ffffff',r=34,a=1): c.drawPath(rr(x,y,w,h,r),P(cor,a=a))
def opcao(c,l,letra,cor,rot=-6,x=170,y=330): 
    e=mola(l,.05,.32,2.0); 
    if e<=0: return
    c.save(); c.resetMatrix(); c.translate(x,y); c.rotate(rot); c.scale(e,e); c.drawPath(rr(-112,-112,224,224,46),P('#000',a=.35,blur=14)); tinta(c,rr(-112,-112,224,224,46),cor,14); texto(c,letra,0,78,230,'#fff6e6','LilitaOne',ink=INK,wi=24); c.restore()
CA,CB2='#e8473f','#3b7fe0'
def voto(c,t,l,ta,tb,cena_a=None,cena_b=None,sub='COMENTA A OU B'):
    """cartão de voto: duas metades"""
    for i,(cor,tx,let,cn) in enumerate(((CA,ta,'A',cena_a),(CB2,tb,'B',cena_b))):
        k=eo(l,.0+i*.12,.45+i*.12); dx=(1-k)*(-1100 if i==0 else 1100); y0=0 if i==0 else 760; c.save(); c.translate(dx,0); q=poli([(0,0),(1080,0),(1080,700),(0,800)]) if i==0 else poli([(0,816),(1080,716),(1080,1930),(0,1930)])
        c.save(); c.clipPath(q,doAntiAlias=True); c.drawRect(skia.Rect.MakeWH(1080,1940),P(sh=grad(540,y0+380,900,[mix(cor,'#ffffff',.18),cor,mix(cor,INK,.6)],[0,.4,1]))); 
        if cn: cn(c,l)
        c.drawRect(skia.Rect.MakeXYWH(0,y0+430 if i==0 else 1150,1080,400 if i==0 else 800),P(sh=glin(0,y0+430 if i==0 else 1150,0,(y0+430 if i==0 else 1150)+300,[C('#080414',0),C('#080414',.85)]))); c.restore(); c.drawPath(q,P(INK,st=16))
        p=1+.05*math.sin(l*6+i*2); c.save(); c.translate(150,y0+(140 if i==0 else 230)); c.scale(p,p); tinta(c,rr(-88,-88,176,176,38),cor,12); texto(c,let,0,62,184,'#fff6e6','LilitaOne',ink=INK,wi=20); c.restore()
        texto(c,tx,540,(650 if i==0 else 1420),92,'#ffffff','BarlowCondensed-Black',ink=INK,wi=22); c.restore()
def segue(c,l,y=300):
    e=mola(l,.3,.35,1.6)
    if e>0: c.save(); c.resetMatrix(); c.translate(540,y); c.scale(e,e); tinta(c,rr(-250,-66,500,132,66),CB,11); texto(c,'SEGUIR',0,38,104,'#ffffff','BarlowCondensed-Black'); c.restore()
def olho_magico(c,fn,x=540,y=860,r=470):
    c.clear(0xff030208); c.save(); c.clipPath(oval(x,y,r,r),doAntiAlias=True); fn(c); c.restore(); tela(c,sh=grad(x,y,r*1.02,[C('#030208',0),C('#030208',.10),C('#030208',.75),C('#030208',1)],[0,.6,.9,1])); c.drawPath(oval(x,y,r,r),P('#2a2038',st=26)); c.drawPath(oval(x,y,r+14,r+14),P(INK,st=10)); c.drawArc(skia.Rect.MakeXYWH(x-r*.86,y-r*.86,r*1.72,r*1.72),205,60,False,P('#ffffff',st=14,a=.18))
def sofa(c,x,y,s=1.,cor='#3f8f86'):
    c.save(); c.translate(x,y); c.scale(s,s); tinta(c,rr(-420,-250,840,300,60),cor,11,som=rr(120,-250,400,320,60)); tinta(c,rr(-470,-120,150,300,60),cor,11); tinta(c,rr(320,-120,150,300,60),mix(cor,INK,.2),11); tinta(c,rr(-340,-60,335,170,36),mix(cor,'#ffffff',.12),10); tinta(c,rr(5,-60,335,170,36),mix(cor,'#ffffff',.04),10); c.restore()
def vela(c,x,y,s,t,acesa=1):
    c.save(); c.translate(x,y); c.scale(s,s); tinta(c,oval(0,4,62,16),'#c9a04a',7); tinta(c,rr(-26,-130,52,134,10),'#f4e8d2',8,som=rr(4,-130,30,140)); c.drawPath(curva([(-26,-112),(-14,-92),(-6,-116),(8,-84),(26,-118),(26,-132),(-26,-132)],True,.4),P('#fff8ea')); risco(c,[(0,-130),(2,-150)],5)
    if acesa: j=ruido(t*6,3)*5; brilho(c,j,-186,330,'#ffb347',.75+.1*ruido(t*8,1)); c.drawPath(curva([(0,-150),(22,-176),(12+j,-216),(j*1.6,-250),(-12+j*.6,-212),(-20,-174)],True,.5),P('#ff9a2e')); c.drawPath(curva([(0,-152),(11,-174),(4+j*.6,-206),(-9,-174)],True,.5),P('#fff2b0'))
    c.restore()
def pessoa_foto(p,e='feliz',fd='#b9a5d6',fl=0):
    def f(c,w,h): c.drawRect(skia.Rect.MakeWH(w,h),P(fd)); gente(c,p,w/2,h*.80,w/360,0,e,pisca=0)
    return f
