#!/usr/bin/env python3
"""Detector de vazios no G-code: em cada camada, compara a fatia da peça (STL) com a área coberta pelos
fios de verdade (cada movimento com extrusão vira uma faixa da largura do fio). O que é peça e não tem fio
em cima é vazio: é onde aparece furo ou fresta na impressão.
Uso: python3 vazios.py <plate_1.gcode> <stl_macho> <stl_femea> [z_min] [--detalhe]
Saída: por peça e por camada, área de vazio (mm²), maior vazio e o raio onde ele está; no fim, a soma."""
import sys, re, math, collections
import numpy as np, trimesh, shapely, manifold3d as m3
from shapely.geometry import LineString, MultiLineString, Polygon, MultiPolygon, Point
from shapely.ops import unary_union

BED, D, GAP = 256.0, 60.75, 3.0
POS = {"macho": (BED / 2 - (D + GAP) / 2, BED / 2), "femea": (BED / 2 + (D + GAP) / 2, BED / 2)}
NUM = re.compile(r'([XYZEIJF])(-?[\d.]+)')


def camadas(path):
    """{z: [(x0,y0,x1,y1,w,feature), ...]} só movimentos com extrusão (arcos viram segmentos curtos)"""
    out = collections.OrderedDict(); z = 0.0; h = 0.2; w = 0.42; feat = ""; x = y = 0.0; started = False
    for line in open(path):
        if line.startswith('; Z_HEIGHT:'):
            z = round(float(line.split(':')[1]), 3); out.setdefault(z, {"h": h, "seg": []}); started = True; continue
        if line.startswith('; LAYER_HEIGHT:'):
            h = float(line.split(':')[1])
            if z in out: out[z]["h"] = h
            continue
        if line.startswith('; LINE_WIDTH:'): w = float(line.split(':')[1]); continue
        if line.startswith('; FEATURE:'): feat = line.split(':', 1)[1].strip(); continue
        c = line.split(';')[0].split()
        if not c or c[0] not in ('G0', 'G1', 'G2', 'G3'): continue
        d = dict((k, float(v)) for k, v in NUM.findall(line.split(';')[0]))
        nx, ny = d.get('X', x), d.get('Y', y)
        if started and d.get('E', 0) > 0 and (nx != x or ny != y) and feat not in ('Custom', 'Brim', 'Skirt'):
            if c[0] in ('G2', 'G3') and ('I' in d or 'J' in d):
                cx, cy = x + d.get('I', 0), y + d.get('J', 0); r = math.hypot(x - cx, y - cy)
                a0 = math.atan2(y - cy, x - cx); a1 = math.atan2(ny - cy, nx - cx); da = a1 - a0
                if c[0] == 'G3' and da <= 0: da += 2 * math.pi
                if c[0] == 'G2' and da >= 0: da -= 2 * math.pi
                n = max(2, int(abs(da) * r / 0.3))
                px, py = x, y
                for i in range(1, n + 1):
                    a = a0 + da * i / n; qx, qy = cx + r * math.cos(a), cy + r * math.sin(a)
                    out[z]["seg"].append((px, py, qx, qy, w, feat)); px, py = qx, qy
            else:
                out[z]["seg"].append((x, y, nx, ny, w, feat))
        x, y = nx, ny
    return out


def secao(mm, z, off):
    """fatia exata (manifold3d) em z, já no lugar da mesa; anéis aninhados por XOR"""
    cs = mm.slice(float(z))
    region = None
    for ring in cs.to_polygons():
        r = np.asarray(ring) + np.asarray(off)
        if len(r) < 3: continue
        p = Polygon(r).buffer(0)
        region = p if region is None else region.symmetric_difference(p)
    return region


def main():
    gpath, sm, sf = sys.argv[1:4]
    zmin = float(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith('--') else 20.0
    detalhe = '--detalhe' in sys.argv
    L = camadas(gpath)
    meshes = {}
    for k, p in (("macho", sm), ("femea", sf)):
        t = trimesh.load(p); c = (t.bounds[0] + t.bounds[1]) / 2
        t.apply_translation([-c[0], -c[1], -t.bounds[0][2]])
        mm = m3.Manifold(m3.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
        meshes[k] = (mm, POS[k], float(t.bounds[1][2]))
    # calibra a posição de cada peça na mesa (o Bambu pode deslocar o arranjo): casa a caixa dos fios com a da fatia
    zs = list(L.keys())
    for k in list(meshes):
        mm, off, ztop = meshes[k]
        zc = min(zs, key=lambda q: abs(q - 12.0))
        sec = secao(mm, zc - L[zc]["h"] / 2, off)
        segs = [s for s in L[zc]["seg"] if (s[0] < BED / 2) == (k == "macho")]
        xs = [s[0] for s in segs] + [s[2] for s in segs]; ys = [s[1] for s in segs] + [s[3] for s in segs]
        b = sec.bounds
        dx = (min(xs) + max(xs)) / 2 - (b[0] + b[2]) / 2; dy = (min(ys) + max(ys)) / 2 - (b[1] + b[3]) / 2
        meshes[k] = (mm, (off[0] + dx, off[1] + dy), ztop)
        print(f"   {k}: ajuste de posição dx={dx:+.3f} dy={dy:+.3f}")
    tot = collections.Counter(); worst = collections.defaultdict(list)
    zprev = {k: 0.0 for k in meshes}           # altura de camada é por peça (as duas podem ter grades diferentes)
    for z, lay in L.items():
        for k, (t, off, ztop) in meshes.items():
            segs = [s for s in lay["seg"] if (s[0] < BED / 2) == (k == "macho")]
            if not segs: continue
            h = round(z - zprev[k], 3); zprev[k] = z
            if z < zmin or z > ztop + 1e-6: continue
            sec = secao(t, z - h / 2, off)
            if sec is None or sec.is_empty: continue
            byw = collections.defaultdict(list)
            for s in segs: byw[round(s[4] / 0.02) * 0.02].append(((s[0], s[1]), (s[2], s[3])))
            cov = unary_union([MultiLineString(v).buffer(w / 2, quad_segs=4) for w, v in byw.items()])
            vo = sec.difference(cov)
            # ignora lascas: só conta vazio que aguenta uma bolinha de 0,08 mm de diâmetro
            vo = vo.buffer(-0.04).buffer(0.04)
            if vo.is_empty: continue
            geoms = list(vo.geoms) if hasattr(vo, 'geoms') else [vo]
            area = sum(gm.area for gm in geoms)
            big = max(geoms, key=lambda gm: gm.area)
            cx, cy = big.centroid.x - off[0], big.centroid.y - off[1]
            tot[k] += area
            worst[k].append((round(area, 2), z, round(big.area, 2), round(math.hypot(cx, cy), 1), len(geoms)))
            if detalhe:
                print(f"{k} z{z:6.2f} h{h:.2f} vazio {area:6.2f} mm2  maior {big.area:5.2f} em r={math.hypot(cx, cy):4.1f}  n={len(geoms)}")
    for k in ("macho", "femea"):
        w = sorted(worst[k], reverse=True)[:8]
        print(f"== {k}: vazio total {tot[k]:.1f} mm2 em {len(worst[k])} camadas; piores (área, z, maior, raio, n): {w}")


if __name__ == "__main__":
    main()
