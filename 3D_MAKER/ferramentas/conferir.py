#!/usr/bin/env python3
"""conferir.py — conferências numéricas do 3D MAKER (v1.16), escritas na casa.

Ideias estudadas em repositórios públicos (só lidas, nada copiado nem instalado,
protocolo DIÓGENES 11.7): 210nacho/pre-3d-print-check, 0oKevino0/claude-cad,
jdilla1277/agentcad, alphadl/mesh-repair-mcp, GeekatplayStudio/Meshwright,
woolimi/bambu-3mf, iconiczack93/bambu-fabricator, heyixuan2/bambu-studio-ai,
TrillyD13/3d-printing-skill, PolyzonOrg/PolyzonMaker.

Uso:
  python3 conferir.py malha PECA.stl|PECA.3mf [--parte NOME] [--genero N] [--volume V --faixa 0.15]
                     [--ar x,y,z ...] [--material x,y,z ...] [--casca-min 1.2]
  python3 conferir.py diff ANTIGO NOVO [--parte NOME] [--zona=x0,y0,z0,x1,y1,z1 ...] [--delta V]
  (com número negativo, use --zona=... com sinal de igual)
  python3 conferir.py fatiado FATIADO.3mf [--faces N] [--chaves overrides.json]
  python3 conferir.py snap --h 1.2 --L 8 --y 0.8 --material PETG [--afinada]
                     [--atraves-camadas] [--varias-vezes]

Saída: uma linha por conferência com OK / AVISO / FALHA / ? (não deu para medir;
"?" nunca conta como OK). Código de saída 0 = tudo OK, 1 = alguma FALHA,
3 = sem falha mas com AVISO ou "?".
"""
import argparse, json, re, sys, zipfile
from collections import defaultdict

import numpy as np

ESTADO = {"OK": 0, "AVISO": 3, "?": 3, "FALHA": 1}
_pior = [0]


def linha(estado, nome, texto):
    print(f"{estado:5s}  {nome}: {texto}")
    if estado == "FALHA":
        _pior[0] = 1
    elif estado in ("AVISO", "?") and _pior[0] == 0:
        _pior[0] = 3


# ---------------------------------------------------------------- leitura
def ler_3mf(caminho):
    """Lê cada malha do .3mf como ESTÁ NO DISCO (sem fundir por distância).
    Devolve [(nome, vértices, triângulos)], um item por objeto/parte."""
    z = zipfile.ZipFile(caminho)
    nomes = {}
    if "Metadata/model_settings.config" in z.namelist():
        ms = z.read("Metadata/model_settings.config").decode("utf-8", "replace")
        for pid, corpo in re.findall(r'<part id="(\d+)"[^>]*>(.*?)</part>', ms, re.S):
            n = re.search(r'key="name" value="([^"]*)"', corpo)
            if n:
                nomes[pid] = n.group(1)
    saida = []
    for arq in z.namelist():
        if not arq.endswith(".model"):
            continue
        txt = z.read(arq).decode("utf-8", "replace")
        for oid, malha in re.findall(r'<object id="(\d+)"[^>]*>\s*<mesh>(.*?)</mesh>', txt, re.S):
            v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', malha), float)
            t = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', malha), int)
            if len(v) and len(t):
                saida.append((nomes.get(oid, f"objeto {oid}"), v, t))
    if not saida:
        raise SystemExit("nenhuma malha no .3mf")
    return saida


def carregar_partes(caminho):
    import trimesh
    if caminho.lower().endswith(".3mf"):
        return [(n, trimesh.Trimesh(v, f, process=False)) for n, v, f in ler_3mf(caminho)]
    return [(caminho.rsplit("/", 1)[-1], trimesh.load(caminho, force="mesh", process=False))]


def carregar(caminho):
    import trimesh
    partes = carregar_partes(caminho)
    return partes[0][1] if len(partes) == 1 else trimesh.util.concatenate([m for _, m in partes])


def fundir_exato(m):
    """Funde só vértices de posição EXATAMENTE igual (nunca por distância)."""
    import trimesh
    _, inv = np.unique(m.vertices, axis=0, return_inverse=True)
    uniq = np.zeros((inv.max() + 1, 3)); uniq[inv] = m.vertices
    return trimesh.Trimesh(uniq, inv.reshape(-1)[m.faces], process=False)


def ponto(s):
    return np.array([float(x) for x in s.split(",")])


# ---------------------------------------------------------------- malha
def cmd_malha(a):
    partes = carregar_partes(a.arquivo)
    if len(partes) > 1:
        print(f"{a.arquivo}: {len(partes)} partes; cada uma é conferida sozinha")
        print("       (--volume, --genero, --ar e --material valem para a parte indicada em --parte)")
    for nome, m0 in partes:
        print(f"\n=== parte: {nome}")
        usa = (a.parte is None and len(partes) == 1) or (a.parte is not None and a.parte in nome)
        conferir_malha(fundir_exato(m0), a, usa)
    return _pior[0]


def conferir_malha(m, a, usa_alvos):
    F = m.faces
    print(f"{len(m.vertices)} vértices, {len(F)} triângulos (relido do disco)")

    # degenerados e duplicados
    area = m.area_faces
    deg = int(((F[:, 0] == F[:, 1]) | (F[:, 1] == F[:, 2]) | (F[:, 0] == F[:, 2]) | (area < 1e-12)).sum())
    dup = len(F) - len(np.unique(np.sort(F, axis=1), axis=0))
    linha("OK" if deg == 0 else "FALHA", "triângulos degenerados", f"{deg} (o Bambu descarta os de área zero ao importar)")
    linha("OK" if dup == 0 else "AVISO", "triângulos duplicados", str(dup))

    # arestas: abertas, não-manifold, enrolamento invertido
    e = np.sort(m.edges, axis=1)
    _, cont = np.unique(e, axis=0, return_counts=True)
    abertas, nmf = int((cont == 1).sum()), int((cont > 2).sum())
    dirig = m.edges
    _, cd = np.unique(dirig, axis=0, return_counts=True)
    invert = int((cd > 1).sum())
    linha("OK" if abertas == 0 else "FALHA", "arestas abertas", f"{abertas} (malha aberta fatia como casca de 1 parede)")
    linha("OK" if nmf == 0 else "FALHA", "arestas não-manifold", str(nmf))
    linha("OK" if invert == 0 else "FALHA", "enrolamento invertido", f"{invert} arestas usadas 2× no mesmo sentido")

    # vértice pinçado: leque de triângulos em volta do vértice partido em >1 grupo
    if len(F) <= 400_000:
        viz = defaultdict(list)
        for fi, tri in enumerate(F):
            for v in tri:
                viz[v].append(fi)
        pinc = 0
        for v, fl in viz.items():
            if len(fl) < 3:
                continue
            pai = {f: f for f in fl}
            def acha(x):
                while pai[x] != x:
                    pai[x] = pai[pai[x]]; x = pai[x]
                return x
            arestas = defaultdict(list)
            for f in fl:
                for w in F[f]:
                    if w != v:
                        arestas[w].append(f)
            for fs_ in arestas.values():
                for f2 in fs_[1:]:
                    pai[acha(f2)] = acha(fs_[0])
            if len({acha(f) for f in fl}) > 1:
                pinc += 1
        linha("OK" if pinc == 0 else "AVISO", "vértice pinçado", f"{pinc} (is_watertight não pega)")
    else:
        linha("?", "vértice pinçado", "malha grande demais para a busca (>400 mil triângulos)")

    corpos = m.split(only_watertight=False)
    vols = np.array([c.volume for c in corpos])
    vmax = np.abs(vols).max() if len(vols) else 0
    print(f"corpos: {len(corpos)}; volumes (mm³): {', '.join(f'{x:.1f}' for x in sorted(vols, key=abs, reverse=True)[:8])}")
    # migalhas relativas
    mig = int((np.abs(vols) < 0.001 * vmax).sum())
    linha("OK" if mig == 0 else "AVISO", "migalhas (<0,1 % do maior corpo)", f"{mig}; tirar ANTES de reescalar para a altura")
    # orientação por corpo
    for i, c in enumerate(corpos):
        if vols[i] >= 0 or not c.is_watertight:
            continue
        dentro = False
        for j, o in enumerate(corpos):
            if j != i and vols[j] > 0 and o.is_watertight:
                try:
                    dentro = bool(o.contains(c.vertices[:1])[0])
                except Exception:
                    pass
                if dentro:
                    break
        if dentro:
            linha("OK", f"corpo {i} avesso dentro de outro", f"{vols[i]:.1f} mm³ = cavidade (oco, bolso)")
        else:
            linha("FALHA", f"corpo {i} do avesso", f"{vols[i]:.1f} mm³ e não está dentro de nenhum corpo")
    # corpo positivo dentro de outro positivo = casca interna sobreposta (malha de IA)
    pos = [i for i in range(len(corpos)) if vols[i] > 0 and corpos[i].is_watertight]
    for i in pos:
        for j in pos:
            if i != j and abs(vols[j]) > abs(vols[i]):
                try:
                    if corpos[j].contains(corpos[i].vertices[:1])[0]:
                        linha("AVISO", f"corpo {i} dentro do corpo {j}", "casca sobreposta: unir antes de fatiar")
                        break
                except Exception:
                    pass

    # gênero
    if not usa_alvos:
        a = argparse.Namespace(genero=None, volume=None, faixa=a.faixa, ar=None, material=None, casca_min=a.casca_min)
    if m.is_watertight:
        chi = len(m.vertices) - len(np.unique(e, axis=0)) + len(F)
        genero = (2 * len(corpos) - chi) // 2
        if a.genero is None:
            linha("OK", "gênero (furos passantes)", f"{genero} (declare --genero para conferir)")
        else:
            linha("OK" if genero == a.genero else "FALHA", "gênero (furos passantes)",
                  f"medido {genero}, esperado {a.genero} (reparo que tapa furo de projeto muda o gênero)")

    # casca que fatia sem preenchimento: espessura média 2V/A
    vol, area_t = abs(m.volume), m.area
    esp = 2 * vol / area_t if area_t else 0
    maior = float(np.max(m.extents))
    if maior >= 10 and esp < a.casca_min:
        linha("AVISO", "espessura média 2V/A", f"{esp:.2f} mm < {a.casca_min} numa peça de {maior:.0f} mm: parece casca oca")
    else:
        linha("OK", "espessura média 2V/A", f"{esp:.2f} mm")

    # volume esperado (faixa vem do pedido, nunca da própria peça)
    if a.volume:
        lo, hi = a.volume * (1 - a.faixa), a.volume * (1 + a.faixa)
        linha("OK" if lo <= vol <= hi else "FALHA", "volume",
              f"medido {vol:.1f} mm³; esperado {a.volume:.1f} ±{a.faixa*100:.0f} % (pega casca não feita, não pega erro pequeno de parede)")
    else:
        print(f"       volume medido {vol:.1f} mm³ (informe --volume calculado pelas cotas para conferir)")

    # pontos de intenção
    if (a.ar or a.material):
        if not m.is_watertight:
            linha("?", "pontos ar/material", "malha não fechada: não dá para dizer dentro/fora")
        else:
            for p in a.ar or []:
                d = bool(m.contains([ponto(p)])[0])
                linha("FALHA" if d else "OK", f"ar em {p}", "tem material" if d else "vazio")
            for p in a.material or []:
                d = bool(m.contains([ponto(p)])[0])
                linha("OK" if d else "FALHA", f"material em {p}", "tem material" if d else "vazio")

    # apoio na mesa
    zmin = m.bounds[0][2]
    linha("OK" if abs(zmin) < 0.01 else "AVISO", "ponto mais baixo da parte", f"z = {zmin:.3f} (a parte que apoia na mesa deve dar 0; fora de 0 o Bambu fatia no ar)")


# ---------------------------------------------------------------- diff
def cmd_diff(a):
    import manifold3d as m3
    def man(caminho):
        import trimesh
        partes = carregar_partes(caminho)
        if a.parte:
            partes = [x for x in partes if a.parte in x[0]]
            if not partes:
                raise SystemExit(f"{caminho}: nenhuma parte com '{a.parte}' no nome")
        t = fundir_exato(trimesh.util.concatenate([m for _, m in partes]))
        mesh = m3.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32))
        M = m3.Manifold(mesh)
        if M.status() != m3.Error.NoError:
            raise SystemExit(f"{caminho}: malha não é variedade fechada ({M.status()}); diff indisponível (não é 'igual')")
        return M
    A, B = man(a.antigo), man(a.novo)
    va, vb = A.volume(), B.volume()
    so_a, so_b, comum = A - B, B - A, A ^ B
    vsa, vsb, vc = so_a.volume(), so_b.volume(), comum.volume()
    print(f"volume antigo {va:.2f}, novo {vb:.2f}, comum {vc:.2f}, só-antigo {vsa:.2f}, só-novo {vsb:.2f}, IoU {vc/(va+vb-vc):.4f}")
    if abs(va - (vc + vsa)) > 1e-3 * max(va, 1):
        linha("?", "conservação", "volume antigo ≠ comum + só-antigo: booleana não confiável")
    if a.delta is not None:
        d = vb - va
        linha("OK" if abs(d - a.delta) <= max(0.05 * abs(a.delta), 0.5) else "FALHA", "delta de volume",
              f"medido {d:+.2f} mm³, esperado pelo pedido {a.delta:+.2f}")
    if a.zona:
        caixa = None
        for zs in a.zona:
            c = [float(x) for x in zs.split(",")]
            k = m3.Manifold.cube([c[3]-c[0], c[4]-c[1], c[5]-c[2]]).translate([c[0], c[1], c[2]])
            caixa = k if caixa is None else caixa + k
        fora_a, fora_b = (so_a - caixa).volume(), (so_b - caixa).volume()
        tol = 0.002
        linha("OK" if fora_a <= tol and fora_b <= tol else "FALHA", "mudança só na zona do pedido",
              f"fora da zona: sumiu {fora_a:.3f} mm³, apareceu {fora_b:.3f} mm³ (tolerância {tol})")
    else:
        print("       declare --zona x0,y0,z0,x1,y1,z1 onde o pedido muda a peça para provar que o resto ficou igual")
    return _pior[0]


# ---------------------------------------------------------------- fatiado
def cmd_fatiado(a):
    z = zipfile.ZipFile(a.arquivo)
    nomes = z.namelist()
    gc = [n for n in nomes if re.match(r"Metadata/plate_\d+\.gcode$", n)]
    vazios = [n for n in gc if z.getinfo(n).file_size == 0]
    if not gc:
        linha("?", "G-code dentro do .3mf", "não tem: é o projeto, não o fatiado. Rode no .3mf exportado pelo fatiador (--export-3mf)")
    else:
        linha("OK" if not vazios else "FALHA", "G-code dentro do .3mf", f"{len(gc)} mesa(s), {len(vazios)} vazia(s)")
    if "Metadata/slice_info.config" in nomes:
        si = z.read("Metadata/slice_info.config").decode("utf-8", "replace")
        fora = re.findall(r'key="outside" value="true"', si)
        linha("OK" if not fora else "FALHA", "peça fora da mesa", f"{len(fora)} mesa(s) com outside=true")
        avisos = re.findall(r'<warning msg="([^"]*)"', si)
        linha("OK" if not avisos else "AVISO", "avisos do fatiador", "; ".join(avisos) or "nenhum")
        for p in re.findall(r'key="prediction" value="(\d+)"', si):
            print(f"       tempo {int(p)//3600}h{int(p)%3600//60:02d}")
        for w in re.findall(r'key="weight" value="([\d.]+)"', si):
            print(f"       peso {w} g")
    else:
        linha("?", "slice_info.config", "não existe: o arquivo não foi fatiado")
    if "Metadata/project_settings.config" in nomes:
        ps = json.loads(z.read("Metadata/project_settings.config"))
        print(f"       impressora {ps.get('printer_settings_id')}; processo {ps.get('print_settings_id')}; "
              f"filamento {ps.get('filament_settings_id')}; mesa {ps.get('curr_bed_type')}; altura útil {ps.get('printable_height')}")
        comp = {k: ps.get(k) for k in ("xy_hole_compensation", "xy_contour_compensation", "enable_circle_compensation")}
        nz = {k: v for k, v in comp.items() if v not in (None, "0", 0, "0.0")}
        linha("OK" if not nz else "AVISO", "compensação do fatiador", f"{nz or 'zerada'} (se não for 0, a folga desenhada entra duas vezes)")
        if a.chaves:
            esper = json.load(open(a.chaves))
            difs = {k: (v, ps.get(k)) for k, v in esper.items() if str(ps.get(k)) != str(v) and ps.get(k) != [str(v)]}
            linha("OK" if not difs else "FALHA", "chaves pedidas no fatiado", str(difs) if difs else "todas como pedido")
    if a.faces and "Metadata/model_settings.config" in nomes:
        ms = z.read("Metadata/model_settings.config").decode("utf-8", "replace")
        fc = sum(int(x) for x in re.findall(r'face_count="(\d+)"', ms))
        linha("OK" if fc == a.faces else "FALHA", "triângulos depois do Bambu", f"{fc} contra {a.faces} gravados (diferente = o Bambu reparou a malha)")
    return _pior[0]


# ---------------------------------------------------------------- snap-fit
LIM = {"PETG": (3.0, 1.8), "PLA": (2.0, 1.2)}   # % de deformação: monta 1 vez / várias vezes [REFERÊNCIA]
E_MPA = {"PETG": 1460, "PLA": 2300}


def cmd_snap(a):
    K = 1.09 if a.afinada else 0.67
    eps = a.h * a.y / (K * a.L ** 2) * 100
    lim = LIM[a.material][1 if a.varias_vezes else 0]
    if a.atraves_camadas:
        lim /= 2
    linha("OK" if eps <= lim else "FALHA", "deformação do braço",
          f"{eps:.2f} % (limite {lim:.2f} % {a.material}, {'várias' if a.varias_vezes else 'uma'} montagem(ns)"
          f"{', dobra através das camadas' if a.atraves_camadas else ''})")
    if eps > lim:
        Lmin = (a.h * a.y / (K * lim / 100)) ** 0.5
        print(f"       braço mínimo para esse h e curso: L ≥ {Lmin:.1f} mm (ou h menor)")
    if a.b:
        P = a.b * a.h ** 2 / 6 * E_MPA[a.material] * eps / 100 / a.L
        print(f"       força para dobrar ≈ {P:.1f} N (E {E_MPA[a.material]} MPa); raiz com raio ≥ {0.5*a.h:.2f} mm")
    return _pior[0]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    m = s.add_parser("malha"); m.add_argument("arquivo"); m.add_argument("--parte"); m.add_argument("--genero", type=int)
    m.add_argument("--volume", type=float); m.add_argument("--faixa", type=float, default=0.15)
    m.add_argument("--ar", nargs="*"); m.add_argument("--material", nargs="*"); m.add_argument("--casca-min", type=float, default=1.2)
    d = s.add_parser("diff"); d.add_argument("antigo"); d.add_argument("novo"); d.add_argument("--parte"); d.add_argument("--zona", nargs="*"); d.add_argument("--delta", type=float)
    f = s.add_parser("fatiado"); f.add_argument("arquivo"); f.add_argument("--faces", type=int); f.add_argument("--chaves")
    n = s.add_parser("snap"); n.add_argument("--h", type=float, required=True); n.add_argument("--L", type=float, required=True)
    n.add_argument("--y", type=float, required=True); n.add_argument("--b", type=float); n.add_argument("--material", default="PETG", choices=list(LIM))
    n.add_argument("--afinada", action="store_true"); n.add_argument("--atraves-camadas", action="store_true"); n.add_argument("--varias-vezes", action="store_true")
    a = p.parse_args()
    r = {"malha": cmd_malha, "diff": cmd_diff, "fatiado": cmd_fatiado, "snap": cmd_snap}[a.cmd](a)
    print({0: "RESULTADO: OK", 1: "RESULTADO: FALHA", 3: "RESULTADO: OK COM AVISO / ? (ler antes de entregar)"}[r])
    sys.exit(r)


if __name__ == "__main__":
    main()
