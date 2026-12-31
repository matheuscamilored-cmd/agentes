"""luz_foco.py: a luz que fecha na hora do susto (aprovada pelo Matheus em 31/12/2026, final da Festa do Pijama).
So um pedaco fica aceso e o resto cai no preto. Chamar por ultimo, depois de desenhar a cena e ainda dentro da camera:
    luz(c, k, x, y, r, cor)      k 0 = luz normal .. 1 = terror | (x,y) o que fica aceso, em coordenadas da cena | r = raio
Suba o k aos poucos (0,3 a 0,8 s) na virada; cena comum fica com k=0. Nunca no primeiro quadro do video sem algo aceso."""
from palco import *
def luz(c,k,x,y,r=640,cor='#fff4d8'):
    k=cl(k)
    if k<=.01: return
    m=c.getTotalMatrix(); p=m.mapXY(x,y); x,y=p.x(),p.y(); r=lp(1700,r*m.mapRadius(1.)*1.55,k**.7)
    tela(c,'#7a7a8a',a=.34*k,bm=BM.kSaturation); f=lambda q: C(mix('#ffffff',q,k))
    tela(c,sh=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[f(cor),f(mix(cor,'#8d86a8',.45)),f('#3a3560'),f('#0d0b20'),f('#030208')],[0,.34,.62,.84,1]),bm=BM.kMultiply)
    c.save(); c.resetMatrix(); brilho(c,x,y+r*.10,r*.62,cor,.16*k); c.restore()
