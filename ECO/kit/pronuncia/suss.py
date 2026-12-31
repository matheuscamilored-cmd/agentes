"""suss.py a.wav [...] : o quanto um sussurro parece de gente. Compara com sussurros de gente (so' os numeros de 14 gravacoes CC0, em sussurro_gente.json; entram as 13 com corda ate 0,30).
 corda  = parte da fala com a corda vibrando (sussurro real: ate 0,25)
 faixas = quanto de som em cada altura (dB, contra a media), so onde ha fala
 vc     = quanto a vogal fica abaixo do s/f/x (dB)   vai = sobe e desce do volume (dB)   lisa = 0 tom puro .. 1 ar puro"""
import sys,json,os,numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(AQUI)); import atuacao as T
SR=16000; F=[(150,350),(350,700),(700,1200),(1200,2000),(2000,3200),(3200,5000),(5000,7600)]
def mede(f):
    x=T.ler(f); n=512; h=160; q=np.lib.stride_tricks.sliding_window_view(x,n)[::h]*np.hanning(n); P=np.abs(np.fft.rfft(q,1024))**2+1e-12; fr=np.fft.rfftfreq(1024,1/SR)
    e=10*np.log10(P.sum(1)); on=e>np.percentile(e,95)-30; P=P[on]; e=e[on]
    B=np.array([P[:,(fr>=a)&(fr<b)].mean(1) for a,b in F]).T; lt=10*np.log10(B.mean(0)); lt-=lt.mean()
    alto=10*np.log10((P[:,fr>3500].sum(1))/(P[:,(fr>150)&(fr<2500)].sum(1))); c=e[alto>5]; v=e[alto<-2]
    vc=np.percentile(c,75)-np.percentile(v,75) if len(c)>5 and len(v)>5 else np.nan
    g=P[:,(fr>300)&(fr<6000)]; lisa=np.median(np.exp(np.log(g).mean(1))/g.mean(1))
    m=T.medir(x); return dict(corda=round(float(m['corda']),2),faixas=[round(float(a),1) for a in lt],vc=round(float(vc),1),vai=round(float(np.std(e)),1),lisa=round(float(lisa),3))
if __name__=='__main__':
    H=json.load(open(AQUI+'/sussurro_gente.json'))
    H=[h for h in H if h['corda']<=.3]; M=np.array([h['faixas'] for h in H]); print('GENTE n',len(H),M.mean(0).round(1),'+-',M.std(0).round(1),'vc',np.nanmean([h['vc'] for h in H]).round(1),'vai',np.mean([h['vai'] for h in H]).round(1),'lisa',np.mean([h['lisa'] for h in H]).round(3))
    for f in sys.argv[1:]:
        d=mede(f); z=np.sqrt(np.mean(((np.array(d['faixas'])-M.mean(0))/M.std(0))**2)); print(os.path.basename(f)[:22].ljust(22),'longe',round(float(z),2),d)
