"""python3 render.py epNN [cenas...]  -> epNN/seg/NN.mp4 (só as pedidas) e epNN/video.mp4 (tudo junto, sem som)"""
import sys,os,subprocess,importlib.util,time; from multiprocessing import Pool
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.abspath(os.environ.get('PALCO_RAIZ','.')); ep=sys.argv[1]; D=f'{RAIZ}/{ep}'; sys.path.insert(0,AQUI)
def carrega():
    sp=importlib.util.spec_from_file_location('cenas',D+'/cenas.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
M=None
def cena(j):
    global M
    if M is None: M=carrega()
    import skia,numpy as np
    i,f0,f1=j; t0=time.time(); S=skia.Surface(1080,1920); c=S.getCanvas(); out=f'{D}/seg/{i:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','18','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
    for fi in range(f0,f1): c.restoreToCount(1); c.resetMatrix(); M.quadro_em(c,fi/24+1e-4,fi); p.stdin.write(S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait(); print(f'cena {i:02d} {f1-f0}q {time.time()-t0:.0f}s',flush=True); return i
if __name__=='__main__':
    m=carrega(); os.makedirs(D+'/seg',exist_ok=True); T=[round(a*24) for a,_ in m.CENAS]+[round(m.DUR*24)]; J=[(i,T[i],T[i+1]) for i in range(len(T)-1)]
    q=[int(x) for x in sys.argv[2:]]; Q=[j for j in J if (j[0] in q if q else True)]; Q.sort(key=lambda j:j[1]-j[2]); t=time.time()
    with Pool(int(os.environ.get('NUCLEOS',4))) as P: 
        for _ in P.imap_unordered(cena,Q): pass
    open(D+'/seg/lista.txt','w').write(''.join(f"file '{i:02d}.mp4'\n" for i,_,_ in J)); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',D+'/seg/lista.txt','-c','copy',D+'/video.mp4'],check=True); print('PRONTO',round(time.time()-t))
