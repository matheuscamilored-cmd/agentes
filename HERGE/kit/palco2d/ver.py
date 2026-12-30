"""python3 ver.py epNN folha.png t1 t2 ... : folha de contato nos segundos pedidos"""
import os; RAIZ=os.path.abspath(os.environ.get('PALCO_RAIZ','.'))  # pasta que guarda epNN/
import sys,importlib.util,time; ep=sys.argv[1]; ts=[float(x) for x in sys.argv[3:]]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sp=importlib.util.spec_from_file_location('cenas',f'{RAIZ}/{ep}/cenas.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
import skia,traceback
n=len(ts); col=min(5,n); lin=-(-n//col); w=400 if col>2 else 540; h=int(w*16/9); F=skia.Surface(col*w,lin*h); S=skia.Surface(1080,1920)
for i,t in enumerate(ts):
    a=time.time()
    try: m.quadro_em(S.getCanvas(),t,int(t*24))
    except Exception: traceback.print_exc(limit=-3); S.getCanvas().restoreToCount(1)
    b=time.time()-a; F.getCanvas().drawImageRect(S.makeImageSnapshot(),skia.Rect.MakeXYWH(i%col*w,i//col*h,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); print(f'{t}:{b:.2f}',end=' ')
F.makeImageSnapshot().save(sys.argv[2],skia.kJPEG,88) if hasattr(skia,'kJPEG') else F.makeImageSnapshot().save(sys.argv[2])
