"""capa.py: capa(ep, cena(c), titulo=[(linha, tamanho, [(trecho, vermelho?)...])], rodape='EPISÓDIO 1', nome='serie_ep01') -> epNN/<nome>_capa.jpg e <nome>_capa_feed.jpg (recorte 3:4 do feed).
Sem nome, usa a pasta da série e o episódio: cada capa tem de sair com um nome só dela (HERGÉ 8.30, item 8)"""
import os; RAIZ=os.path.abspath(os.environ.get('PALCO_RAIZ','.'))  # pasta que guarda epNN/
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cena import *
def capa(ep,cena,titulo,rodape='EPISÓDIO 1',topo=330,base=1600,dec=None,esc_topo=.80,nome=None):
    S=skia.Surface(1080,1920); c=S.getCanvas(); c.clear(0xff05030f); n=c.save(); cena(c); c.restoreToCount(n); grao(c,3,.08)
    c.drawPaint(P(sh=glin(0,0,0,900,[C('#05030f',esc_topo),C('#05030f',esc_topo*.55),C('#05030f',0)]))); c.drawPaint(P(sh=glin(0,1320,0,1920,[C('#05030f',0),C('#05030f',.72),C('#05030f',.95)])))
    y=topo
    for tam,partes in titulo:
        F=texto.__globals__['fonte']('LilitaOne',tam); L=[F.measureText(p) for p,_ in partes]; x=540-sum(L)/2; y+=tam*.78
        for fora in(1,0):
            xx=x
            for (p,v),w in zip(partes,L):
                if fora: q=P(INK,st=tam*.20); c.drawString(p,xx,y,F,q); c.drawString(p,xx,y+tam*.05,F,q)
                else: c.drawString(p,xx,y,F,P('#ff2f3a' if v else '#ffffff'))
                xx+=w
        y+=tam*.16
    texto(c,rodape,540,base,118,'#ffd24a','LilitaOne',ink=INK,wi=24)
    if dec: texto(c,dec,540,base+96,80,'#ffffff','LilitaOne',ink=INK,wi=18)
    I=S.makeImageSnapshot(); D=f'{RAIZ}/{ep}/'+(nome or f'{os.path.basename(RAIZ)}_{ep}')+'_'; I.save(D+'capa.png'); 
    import subprocess; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'capa.png','-q:v','2',D+'capa.jpg'],check=True); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'capa.png','-vf','crop=1080:1440:0:240,scale=360:-1','-q:v','3',D+'capa_feed.jpg'],check=True)
