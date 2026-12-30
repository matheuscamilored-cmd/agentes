"""Fiscal do movimento: roda a passada (ou uma lista de poses) e acusa joelho/cotovelo ao contrario, pe escorregando, pe furando o chao, braco e perna do mesmo lado juntos e junta que da tranco."""
import sys,math
from movimento import *
def conferir(poses,avancos,fps,corpo=CORPO,nome=''):
    """poses = lista de dicts de passada(); avancos = quanto o corpo ja andou em cada quadro (px). devolve lista de falhas"""
    F=[]; k=corpo; n=len(poses); L=k['coxa']+k['canela']; mx=dict(kmin=999,kmax=-999,cmin=999,cmax=-999,desl=0,furo=0,tran=0)
    def sola(d): 
        x,y=d['tornozelo']; P=[gira(k['calc'],k['torn'],d['pe']),gira(k['bola'],k['torn'],d['pe'])]; return [(x+a,y+b) for a,b in P]
    for lado in('perto','longe'):
        fk=[flexao(p[lado]['quadril'],p[lado]['joelho'],p[lado]['tornozelo']) for p in poses]; fc=[-flexao(p[lado]['ombro'],p[lado]['cotovelo'],p[lado]['punho']) for p in poses]
        mx.update(kmin=min(mx['kmin'],*fk),kmax=max(mx['kmax'],*fk),cmin=min(mx['cmin'],*fc),cmax=max(mx['cmax'],*fc))
        if min(fk)<-.5: F.append(f'{lado}: joelho dobrou para tras ({min(fk):.0f} graus)')
        if min(fc)<-.5: F.append(f'{lado}: cotovelo dobrou ao contrario ({min(fc):.0f} graus)')
        if max(fk)>150: F.append(f'{lado}: joelho dobrou demais ({max(fk):.0f})')
        for i in range(n):
            a=sola(poses[i][lado]); mx['furo']=max(mx['furo'],max(y for _,y in a))
            if i and poses[i][lado]['apoiado'] and poses[i-1][lado]['apoiado'] and poses[i][lado]['fase']>poses[i-1][lado]['fase']:
                b=sola(poses[i-1][lado]); q=min(range(2),key=lambda q:-min(a[q][1],b[q][1])); mx['desl']=max(mx['desl'],min(abs(a[q][0]+avancos[i]-b[q][0]-avancos[i-1]) for q in(0,1)))
            d=poses[i][lado]
            for A,B,l in(('quadril','joelho',k['coxa']),('joelho','tornozelo',k['canela']),('ombro','cotovelo',k['braco']),('cotovelo','punho',k['ante'])):
                r=math.hypot(d[A][0]-d[B][0],d[A][1]-d[B][1])
                if abs(r-l)>l*.03: F.append(f'{lado} quadro {i}: osso {A}-{B} esticou ({r:.0f} em vez de {l})'); break
        for s in(fk,fc):
            for i in range(2,n): mx['tran']=max(mx['tran'],abs(s[i]-2*s[i-1]+s[i-2])*(fps/24)**2)
        m_=[p[lado]['punho'][0]-p[lado]['ombro'][0] for p in poses]; q_=[p[lado]['tornozelo'][0] for p in poses]; mm,mq=sum(m_)/n,sum(q_)/n; r=sum((a-mm)*(b-mq) for a,b in zip(m_,q_))
        if r>0: F.append(f'{lado}: braco vai junto com a perna do mesmo lado (tem que ser oposto)')
    if mx['desl']>2.5: F.append(f"pe apoiado escorrega {mx['desl']:.1f} px por quadro")
    if mx['furo']>3: F.append(f"pe entra {mx['furo']:.0f} px no chao")
    if mx['tran']>30: F.append(f"junta da tranco ({mx['tran']:.0f} graus/quadro^2)")
    return F,mx
if __name__=='__main__':
    ruim=0
    for j in (sys.argv[1:] or JEITOS):
        n=max(24,round(ciclo(j)*24)); P=[passada(i/n,j) for i in range(2*n)]; A=[avanco(i/n,j) for i in range(2*n)]; F,m=conferir(P,A,24); ruim+=bool(F)
        print(f"{'OK   ' if not F else 'FALHA'} {j:11s} joelho {m['kmin']:.0f}..{m['kmax']:.0f}  cotovelo {m['cmin']:.0f}..{m['cmax']:.0f}  escorrega {m['desl']:.1f}px  furo {m['furo']:.1f}px  tranco {m['tran']:.0f}"); [print('      -',x) for x in F]
    sys.exit(ruim)
