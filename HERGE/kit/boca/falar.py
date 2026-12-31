"""falar.py: um desenho parado falando, do inicio ao fim.
  python falar.py formas desenho.png pontos.json folha.jpg          todas as formas da boca, para conferir ANTES de gravar
  python falar.py video desenho.png pontos.json voz.wav "Texto exato." saida.mp4 [--qps 30] [--exagero 1.15]
pontos.json: {"cima":[[x,y],...],"baixo":[...],"labio":[...],"queixo":[...]} da esquerda para a direita, em pixels do desenho.
  cima = borda de cima da abertura (ou a linha da boca, se fechada); baixo = borda de baixo; labio = fim do labio de baixo; queixo = contorno do queixo.
  boca fechada: "baixo" repete a linha e entra "vao" (quanto abre num "e", ~36 num rosto de 600 px). Outros ajustes: os nomes do BocaDesenho."""
import sys,json,subprocess,numpy as np,cv2
from boca_desenho import BocaDesenho
FORMAS=[('desenho',None),('pele limpa',0),('a',dict(abre=.95)),('e',dict(abre=.5,largo=.5)),('i',dict(abre=.26,largo=.85,cerra=.3)),('o',dict(abre=.52,largo=-.8)),('u',dict(abre=.24,largo=-1)),('s',dict(abre=.12,largo=.3,cerra=1)),('x',dict(abre=.16,largo=-.45,cerra=.9)),('f v',dict(dente=1,largo=.1)),('m b p',dict(fecha=1)),('meio',dict(abre=.3))]
def boca(des,pts):
    im=cv2.imread(des)
    if im is None: raise SystemExit('nao abri '+des)
    return BocaDesenho(im,**{k:tuple(v) if k in('folga','alt','esp') else v for k,v in json.load(open(pts)).items()})
def formas(des,pts,sai):
    B=boca(des,pts); r=slice(B.y0,B.y1),slice(B.x0,B.x1); L=[]
    for n,k in FORMAS:
        o=(B.im if k is None else B.placa if k==0 else B(**k))[r]; o=cv2.resize(o,(420,int(420*o.shape[0]/o.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(o,n,(10,28),0,.9,(255,255,255),2,cv2.LINE_AA); L.append(o)
    cv2.imwrite(sai,np.vstack([np.hstack(L[i:i+4]) for i in range(0,12,4)]))
def video(des,pts,voz,texto,sai,qps=30,exagero=1.15):
    from curva_boca import boca_de
    B=boca(des,pts); S,T,C=boca_de(voz,texto,qps,exagero=exagero); h,w=B.im.shape[:2]; w-=w%2; h-=h%2
    f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(qps),'-i','-','-i',voz,'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac',sai],stdin=subprocess.PIPE)
    for i in range(len(T)): f.stdin.write(B(**{k:float(v[i]) for k,v in C.items()})[:h,:w].tobytes())
    f.stdin.close(); f.wait(); print(len(T),'quadros em',sai)
if __name__=='__main__':
    A=sys.argv[1:]; op=dict(zip(A[6::2],A[7::2]))
    if len(A)==4 and A[0]=='formas': formas(*A[1:])
    elif len(A)>=6 and A[0]=='video': video(*A[1:6],qps=int(op.get('--qps',30)),exagero=float(op.get('--exagero',1.15)))
    else: sys.exit(__doc__)
