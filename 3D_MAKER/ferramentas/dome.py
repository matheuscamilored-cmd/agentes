import sys, re, math
# per layer (top region): outer-wall radius and inner radius of each object, features, speeds
G=sys.argv[1]; CX={'m':float(sys.argv[2]),'f':float(sys.argv[3])}; CY=float(sys.argv[4]); ZMIN=float(sys.argv[5])
z=0; feat=''; x=y=0; F=0; lh=0
num=re.compile(r'([XYZEF])(-?[\d.]+)')
L={}
for line in open(G):
    if line.startswith('; Z_HEIGHT:'): z=float(line.split(':')[1]); continue
    if line.startswith('; LAYER_HEIGHT:'): lh=float(line.split(':')[1]); continue
    if line.startswith('; FEATURE:'): feat=line.split(':',1)[1].strip(); continue
    if not line.startswith(('G1','G0')): continue
    d=dict((k,float(v)) for k,v in num.findall(line.split(';')[0]))
    if 'F' in d: F=d['F']
    nx=d.get('X',x); ny=d.get('Y',y)
    if d.get('E',0)>0 and ('X' in d or 'Y' in d) and z>=ZMIN:
        o='m' if abs(nx-CX['m'])<abs(nx-CX['f']) else 'f'
        r=math.hypot(nx-CX[o],ny-CY); seg=math.hypot(nx-x,ny-y)
        k=(o,z); e=L.setdefault(k,{'lh':lh,'rmax':0,'rmin':99,'f':{},'v':[]})
        e['f'][feat]=e['f'].get(feat,0)+seg
        if feat in('Outer wall','Overhang wall'): e['rmax']=max(e['rmax'],r); e['v'].append(F/60)
        e['rmin']=min(e['rmin'],r)
    x,y=nx,ny
for o in 'mf':
    prev=None
    print('==',o)
    for (oo,zz),e in sorted(L.items(), key=lambda t:t[0][1]):
        if oo!=o: continue
        step = (prev-e['rmax']) if prev else 0
        ff=' '.join(f"{k[:8]}:{v:.0f}" for k,v in sorted(e['f'].items(),key=lambda t:-t[1])[:4])
        vs=sorted(e['v']); vm=vs[len(vs)//2] if vs else 0
        print(f"z{zz:6.2f} lh{e['lh']:.2f} R{e['rmax']:5.2f} rin{e['rmin']:5.2f} step{step:5.2f} v{vm:4.0f}  {ff}")
        prev=e['rmax']
