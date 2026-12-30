"""Imita a conferência do Bambu Studio 2.8 (TreeSupport::detect_overhangs com check_support_necessity) para achar o
"cantilever flutuante" ANTES de fatiar: camada a camada, balanço = camada − (camada de baixo + h/tan(31°)); cantilever =
vértice do contorno do balanço a mais de 3 mm da faixa apoiada (o Bambu só avisa se passar de 6 mm).
Uso: python3 cantilever_bambu.py peca1.stl [peca2.stl ...]   (STL na posição de impressão)"""
import sys, math
import numpy as np, trimesh
from shapely.geometry import Polygon, MultiPolygon, Point
from shapely.ops import unary_union
from manifold3d import Manifold, Mesh

def carregar(p):
    t = trimesh.load(p)
    return Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))

def secao(m, z):
    g = Polygon()
    for p in m.slice(z).to_polygons():
        if len(p) >= 3:
            g = g.symmetric_difference(Polygon(p).buffer(0))
    return g

def partes(g):
    return [] if g.is_empty else (list(g.geoms) if hasattr(g, 'geoms') else [g])

def filtra(g, lw):
    return unary_union([q for q in partes(g) if not q.buffer(-lw / 2).is_empty])

def analisa(m, h=0.2, h1=0.2, ang=31.0, lw=0.42, z0=0, z1=999):
    bb = m.bounding_box()
    zs = [h1 / 2] + [h1 + h * (i + 0.5) for i in range(int((bb[5] - h1) / h))]
    off = h / math.tan(math.radians(ang))
    ant = None
    res = []
    for z in zs:
        g = filtra(secao(m, z), lw)
        if ant is not None and z0 <= z <= z1 and not g.is_empty:
            lo = ant.buffer(off, join_style=2, mitre_limit=5)
            ov = [q for q in partes(g.difference(lo)) if not q.buffer(-0.1 * lw).is_empty]
            lo2 = lo.buffer(max(lw - off, 0) + 0.1, join_style=2, mitre_limit=5)
            for q in ov:
                cl = q.intersection(lo2)
                if cl.is_empty:
                    res.append((round(z, 2), 'SEM_BASE', round(q.area, 2), [round(v, 1) for v in q.bounds]))
                    continue
                bd = cl.boundary
                dmax = max(bd.distance(Point(p)) for p in q.exterior.coords)
                if dmax > 3.0:
                    res.append((round(z, 2), round(dmax, 2), round(q.area, 2), [round(v, 1) for v in q.bounds]))
        ant = g
    return res

if __name__ == '__main__':
    for p in sys.argv[1:]:
        m = carregar(p)
        r = analisa(m)
        print(p.split('/')[-1], len(r))
        for x in r[:40]:
            print('   ', x)
