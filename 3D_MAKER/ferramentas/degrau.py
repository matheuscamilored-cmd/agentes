# Uso: python3 degrau.py <plate_1.gcode> [limite_mm] [cx_peca1 cx_peca2 cy z_min]  (chama dome.py da mesma pasta)
# Sem os 4 últimos valem os centros do par de cápsulas Ø60 na mesa. Peça única: repita cx.
import sys,subprocess,re
# resumo do degrau radial por camada (do dome.py): maior degrau por faixa e camadas acima do limite
G=sys.argv[1]; lim=float(sys.argv[2]) if len(sys.argv)>2 else 0.25
C=sys.argv[3:7] if len(sys.argv)>6 else ['96.125','159.875','126','21.5']
out=subprocess.run([sys.executable, sys.argv[0].replace('degrau.py','dome.py'), G,*C],capture_output=True,text=True).stdout
piece=None; rows={}
for l in out.splitlines():
    if l.startswith('=='): piece=l.split()[1]; continue
    m=re.match(r'z\s*([\d.]+) lh([\d.]+) R\s*([\d.]+).*step\s*([\d.]+)',l)
    if m: rows.setdefault(piece,[]).append((float(m[1]),float(m[2]),float(m[3]),float(m[4])))
for p,rs in rows.items():
    big=[(z,lh,s) for z,lh,R,s in rs[1:] if s>lim]
    print(f"{p}: {len(rs)} camadas na cúpula, {len(big)} com degrau > {lim}: {[(z,lh,s) for z,lh,s in big]}")
