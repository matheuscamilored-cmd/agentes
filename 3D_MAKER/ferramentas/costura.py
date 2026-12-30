#!/usr/bin/env python3
"""Mede a costura no G-code do Bambu: em cada camada e em cada peça, lista os caminhos de extrusão (trechos sem
deslocamento no meio), onde cada um começa (azimute em relação ao centro da peça; +90° = atrás, −90° = frente),
se tem rampa (Z abaixo da camada no começo) e de que tipo é. Uso: python3 costura.py <gcode> [cx_macho cx_femea cy] [--camadas]"""
import sys, re, math, collections, json
NUM = re.compile(r'([XYZEIJF])(-?[\d.]+)')


def caminhos(path):
    out = []; z = 0.0; zl = 0.0; h = 0.2; w = 0.42; feat = ""; x = y = 0.0; cur = None; started = False; lay = 0
    def fecha():
        nonlocal cur
        if cur and cur["len"] > 0: out.append(cur)
        cur = None
    for line in open(path):
        if line.startswith('; Z_HEIGHT:'): zl = round(float(line.split(':')[1]), 3); started = True; lay += 1; fecha(); continue
        if line.startswith('; LAYER_HEIGHT:'): h = float(line.split(':')[1]); continue
        if line.startswith('; LINE_WIDTH:'): w = float(line.split(':')[1]); continue
        if line.startswith('; FEATURE:'): feat = line.split(':', 1)[1].strip(); fecha(); continue
        c = line.split(';')[0].split()
        if not c or c[0] not in ('G0', 'G1', 'G2', 'G3'): continue
        d = dict((k, float(v)) for k, v in NUM.findall(line.split(';')[0]))
        nx, ny = d.get('X', x), d.get('Y', y); nz = d.get('Z', z)
        e = d.get('E', 0); mov = (nx != x or ny != y)
        if started and mov and e > 0 and feat not in ('Custom',):
            if c[0] in ('G2', 'G3') and ('I' in d or 'J' in d):
                cx, cy = x + d.get('I', 0), y + d.get('J', 0); r = math.hypot(x - cx, y - cy)
                a0 = math.atan2(y - cy, x - cx); a1 = math.atan2(ny - cy, nx - cx); da = a1 - a0
                if c[0] == 'G3' and da <= 0: da += 2 * math.pi
                if c[0] == 'G2' and da >= 0: da -= 2 * math.pi
                l = abs(da) * r
            else: l = math.hypot(nx - x, ny - y)
            if cur is None:
                cur = dict(layer=lay, zl=zl, h=h, feat=feat, x0=x, y0=y, z0=z, len=0.0, e=0.0, zmin=min(z, nz), zmax=max(z, nz), w=[], pts=[(x, y, z)])
            cur["len"] += l; cur["e"] += e; cur["zmin"] = min(cur["zmin"], nz); cur["zmax"] = max(cur["zmax"], nz); cur["w"].append((w, l))
            cur["x1"], cur["y1"], cur["z1"] = nx, ny, nz; cur["pts"].append((nx, ny, nz))
        elif mov and e <= 0:
            fecha()            # deslocamento (ou limpeza) separa caminhos
        x, y, z = nx, ny, nz
    fecha(); return out


def main():
    g = sys.argv[1]; a = [float(v) for v in sys.argv[2:] if not v.startswith('--')]
    cxm, cxf, cy = (a + [99.792, 156.208, 128.0])[:3] if len(a) >= 3 else (99.792, 156.208, 128.0)
    P = caminhos(g)
    res = {}
    for k, cx in (("macho", cxm), ("femea", cxf)):
        pk = [p for p in P if (p["x0"] < 128) == (k == "macho") and p["feat"] not in ("Brim", "Skirt")]
        porl = collections.defaultdict(list)
        for p in pk: porl[(p["layer"], p["zl"])].append(p)
        linhas = []
        for (lay, zl), ps in sorted(porl.items()):
            item = []
            for p in ps:
                az = math.degrees(math.atan2(p["y0"] - cy, p["x0"] - cx)); r0 = math.hypot(p["x0"] - cx, p["y0"] - cy)
                fech = math.hypot(p["x1"] - p["x0"], p["y1"] - p["y0"])
                rampa = p["zmin"] < p["zl"] - 1e-4 or p["z0"] < p["zl"] - 1e-4
                item.append(dict(feat=p["feat"], az=round(az, 1), r=round(r0, 2), len=round(p["len"], 1), fecha=round(fech, 2), rampa=rampa,
                                 w=round(sum(w * l for w, l in p["w"]) / p["len"], 3), dz=round(p["zl"] - p["zmin"], 3)))
            linhas.append(dict(layer=lay, z=zl, h=ps[0]["h"], caminhos=item))
        res[k] = linhas
        # resumo
        print(f"== {k}: {len(linhas)} camadas, {sum(len(l['caminhos']) for l in linhas)} caminhos")
        n = collections.Counter(len(l["caminhos"]) for l in linhas); print("   caminhos por camada:", dict(sorted(n.items())))
        # costura principal = caminho mais longo de Outer wall da camada
        azs = []; semr = 0; frente = []
        for l in linhas:
            ow = [c for c in l["caminhos"] if c["feat"] in ("Outer wall", "Overhang wall")]
            if not ow: continue
            m = max(ow, key=lambda c: c["len"]); azs.append((l["z"], m["az"], m["rampa"], m["len"], len(l["caminhos"])))
            if not m["rampa"]: semr += 1
            if abs(m["az"] - 90) > 15: frente.append((l["z"], m["az"]))
        print(f"   contorno principal: {len(azs)} camadas; partida a 90°±15° em {len(azs) - len(frente)}; fora em {len(frente)}; sem rampa em {semr}")
        if frente:
            zs = [z for z, _ in frente]; print(f"   fora de trás: z {min(zs):.2f} a {max(zs):.2f}; exemplos {frente[:6]} ... {frente[-4:]}")
        if '--camadas' in sys.argv:
            for l in linhas:
                print(f"   z{l['z']:6.2f} h{l['h']:.2f} " + " | ".join(f"{c['feat'][:5]} az{c['az']:7.1f} L{c['len']:6.1f} {'R' if c['rampa'] else '-'}" for c in l["caminhos"]))
    json.dump(res, open(g + ".costura.json", "w")) if '--json' in sys.argv else None


if __name__ == "__main__":
    main()
