"""boca_palco.py: liga a boca nova (som_boca + curva_boca) no boneco 2D por codigo (kit/palco2d + rosto2.py daqui), sem mudar o desenho.
Uso na cena:  B=BocaPalco(wav,texto,t0)   e na fala do boneco:  fala=B(t)      (t = tempo do video; t0 = quando o wav comeca)"""
import numpy as np
from curva_boca import boca_de
class BocaPalco:
    def __init__(s,wav,texto,t0=0.,exagero=1.15): s.S,s.T,s.C=boca_de(wav,texto,60,exagero=exagero); s.t0=t0
    def __call__(s,t):
        from rosto2 import Fala
        q=t-s.t0; c={k:float(np.interp(q,s.T,v,left=0,right=0)) for k,v in s.C.items()}; fa=c['fala']
        if fa<.03: return 0
        la=c['largo']; bico=max(0,-la); est=max(0,la); de=c['dente']; ce=c['cerra']; ab=c['abre']*(1-c['fecha'])*1.02
        ab=max(ab,.17*ce*(1-c['fecha'])); ab=ab*(1-de)+.13*de                        # dentes juntos / labio no dente
        larg=1+.24*est-.54*bico-.06*c['fecha']; dente=max(.75*(1-bico),ce,de); ling=.75*np.clip((c['abre']-.3)*2,0,1)*(1-ce)
        return Fala(1.,(ab*fa,larg*fa+(1-fa),bico*.95,dente,ling))
