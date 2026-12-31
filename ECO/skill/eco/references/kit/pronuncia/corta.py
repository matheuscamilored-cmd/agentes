"""corta.py w.json in out palavra_k : tira a frase de apoio, cortando na pausa antes da palavra k (a 1a palavra e' a 0). w.json sai do palavras.py"""
import sys,json,soundfile as sf,numpy as np
W=json.load(open(sys.argv[1])); i,o,k=sys.argv[2],sys.argv[3],int(sys.argv[4]); w=W[i]; x,sr=sf.read(i); h=int(sr*.01); a,b=w[k-1][1],w[k][2]
E=[20*np.log10(np.sqrt((x[j:j+h]**2).mean())+1e-9) for j in range(int(a*sr),int(b*sr),h)]; Q=[e<max(E)-20 for e in E]; best=(0,0); s=None
for j,q in enumerate(Q+[False]):
    if q and s is None: s=j
    if not q and s is not None: best=max(best,(j-s,j)); s=None
c=a+best[1]*.01-.03; y=x[int(c*sr):].copy(); n=int(.01*sr); y[:n]*=np.linspace(0,1,n); sf.write(o,y,sr); print(o,'corte em',round(c,2),'pausa',best[0]*10,'ms')
