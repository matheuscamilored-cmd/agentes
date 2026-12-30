# confere a fala de uma aula montada: onde caem as pausas, melodia, fim das frases, naturalidade por trecho
import sys,json; sys.path.insert(0,'/root/prod'); import numpy as np, soundfile as sf
from blocos import silencios; from robo_voz import f0suave
i=sys.argv[1]; A=sys.argv[2] if len(sys.argv)>2 else 'aula'; y,sr=sf.read(f'{A}/{i}/voz.wav',dtype='float32'); F=json.load(open(f'{A}/{i}/fala.json')); fr=F['frases']
S=silencios(y,sr,.12); entre=[]; dentro=[]; ruins=[]
# pausa entre frases medida pelo intervalo entre as falas (o respiro não conta como fala)
for (a,b,x,_),(c,d,_,_) in zip(fr,fr[1:]): entre.append(c-b)
for f in fr:
    P=[a for s,a,b in F['fon'] if f[0]-.01<=a<=f[1]+.01 and s in ',:;!?.…—']
    for a,b in S:
        if a>f[0]+.05 and b<f[1]-.03:
            (dentro if any(a-.25<p<b+.25 for p in P) else ruins).append((round(a,1),round(b-a,2),f[2]))
t,l,ok=f0suave(y,sr,5); m=np.median(l[ok]); st=12*(l-m)/np.log(2); q=st[ok]
print(i,'dur',round(len(y)/sr,1),'| palavras/min',round(sum(len(f[2].split()) for f in fr)/(len(y)/sr)*60),'| só na fala',round(sum(len(f[2].split()) for f in fr)/sum(f[1]-f[0] for f in fr)*60))
print('pausa entre frases: média',round(np.mean(entre),2),'de',round(min(entre),2),'a',round(max(entre),2),'| na pontuação de dentro',len(dentro),round(np.mean([d for _,d,_ in dentro]),2) if dentro else '-','| em lugar errado',len(ruins),ruins[:8])
print('melodia: tom',round(float(np.exp(m))),'Hz, variação',round(q.std(),2),'semitons, faixa',round(np.percentile(q,95)-np.percentile(q,5),1))
fim=[]
for a,b,x,_ in fr:
    k=[j for j in range(int(a*100),min(int(b*100),len(st))) if ok[j]]
    if len(k)>25: fim.append((round(float(np.median(st[k[-9:]])-np.median(st[k])),1),x[-1],x[:28]))
print('fim: perguntas',[f for f in fim if f[1]=='?'],'| afirmações média',round(np.mean([f[0] for f in fim if f[1]!='?']),1),'±',round(np.std([f[0] for f in fim if f[1]!='?']),1))
if '--mos' in sys.argv:
    from mos import mos; import torch; mos(y[:sr],sr); torch.set_num_threads(2); print('naturalidade por trecho de 10 s',[mos(y[k:k+10*sr],sr) for k in range(0,len(y)-5*sr,10*sr)])
