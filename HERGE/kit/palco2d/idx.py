"""idx.py epNN s05 s09 ... : números das cenas para o render.py"""
import os; RAIZ=os.path.abspath(os.environ.get('PALCO_RAIZ','.'))  # pasta que guarda epNN/
import sys,importlib.util; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sp=importlib.util.spec_from_file_location('cenas',f'{RAIZ}/{sys.argv[1]}/cenas.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); L=[f.__name__ for _,f,*_ in m.CENAS]
print(*([L.index(x) for x in sys.argv[2:]] if len(sys.argv)>2 else L))
