#!/usr/bin/env python3
"""
Monta projetos .3mf do Bambu Studio "abre e imprime": malha + impressora + processo + filamento
já configurados e salvos dentro do arquivo (Metadata/project_settings.config).

Os perfis de sistema vêm da pasta do Bambu Studio do Matheus (system/BBL, versão 02.08) e são
achatados (herança resolvida). Por cima deles entram só as mudanças da peça (OVERRIDES), que o
Bambu mostra como "modificado" no perfil de sistema.

Uso típico (ver gerar_tudo.py):
    write_project(out, printer="A1", items=[(stl, nome, [(x, y), ...])], overrides={...})
"""
import json, os, uuid, zipfile, io
import numpy as np
import trimesh


def carrega(arq):
    """.npz (V, F) com a indexação do manifold, ou STL (vértices fundidos)"""
    if arq.endswith('.npz'):
        d = np.load(arq); return trimesh.Trimesh(d['V'], d['F'], process=False)
    return trimesh.load(arq)

PROFILES = os.environ.get("BBL_PROFILES", "/mnt/user-data/uploads/BBL")
APP_VERSION = "02.08.02.61"   # Bambu Studio do Matheus

PRINTERS = {
    # impressora: (perfil de máquina, perfil de processo base, perfil de filamento)
    "A1": ("Bambu Lab A1 0.4 nozzle", "0.16mm Optimal @BBL A1", "Generic PETG @BBL A1"),
    "P1S": ("Bambu Lab P1S 0.4 nozzle", "0.16mm Optimal @BBL X1C", "Generic PETG"),
}


def _load(kind, name):
    with open(os.path.join(PROFILES, kind, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def flatten(kind, name):
    """resolve 'inherits' e 'include' (templates de G-code) -> dicionário completo"""
    d = _load(kind, name)
    base = flatten(kind, d["inherits"]) if d.get("inherits") else {}
    for inc in d.get("include", []):
        base.update({k: v for k, v in _load(kind, inc).items() if k not in ("name", "instantiation")})
    out = dict(base)
    out.update({k: v for k, v in d.items() if k not in ("include",)})
    return out


META = {"type", "name", "inherits", "from", "setting_id", "instantiation", "description", "include",
        "compatible_printers", "compatible_printers_condition", "compatible_prints", "compatible_prints_condition",
        "filament_id", "renamed_from", "url"}


def project_config(printer, process_over, filament_over, filament=None, machine_over=None, colour="#F2F2F2"):
    mach_name, proc_name, fil_name = PRINTERS[printer]
    if filament:
        fil_name = filament
    mach, proc, fil = flatten("machine", mach_name), flatten("process", proc_name), flatten("filament", fil_name)
    cfg = {}
    for d in (mach, proc, fil):
        for k, v in d.items():
            if k not in META:
                cfg[k] = v
    # filamento: chaves vetoriais (1 filamento)
    for k, v in filament_over.items():
        cfg[k] = v if isinstance(v, list) else [v]
    for k, v in process_over.items():
        cfg[k] = v
    machine_over = machine_over or {}
    for k, v in machine_over.items():
        cfg[k] = v
    cfg.update({
        "name": "project_settings",
        "from": "project",
        "version": "02.08.00.06",
        "printer_settings_id": mach_name,
        "print_settings_id": proc_name,
        "filament_settings_id": [fil_name],
        "printer_model": mach.get("printer_model", ""),
        "printer_variant": mach.get("printer_variant", "0.4"),
        "inherits_group": ["", "", ""],
        "different_settings_to_system": [";".join(sorted(process_over)), ";".join(sorted(filament_over)), ";".join(sorted(machine_over))],
        "filament_colour": [colour],
        "filament_type": fil.get("filament_type", ["PETG"]),
        "default_filament_colour": [""],
    })
    if "filament_id" in fil:
        cfg["filament_ids"] = [fil["filament_id"]]
    # o Bambu grava tudo como string (ou lista de strings)
    def s(v):
        if isinstance(v, list):
            return [str(x) for x in v]
        return str(v)
    return {k: s(v) for k, v in cfg.items()}, mach


# ------------------------------------------------------------------ 3MF
NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
      'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')


DEC = 6   # v3: 4 casas juntavam vértices a < 0,1 µm (arestas curtas do marching cubes) -> 108 triângulos de área zero no conferir.py


def _mesh_xml(t, paint=None):
    """paint: lista com um valor por triângulo para a pintura de costura do Bambu ("4" = forçar costura,
    "8" = bloquear costura, "" = nada) — mesmo formato do TriangleSelector (triângulo inteiro)"""
    v = np.asarray(t.vertices, dtype=np.float64)
    f = np.asarray(t.faces, dtype=np.int64)
    vs = "\n".join(f'<vertex x="{a:.{DEC}f}" y="{b:.{DEC}f}" z="{c:.{DEC}f}"/>' for a, b, c in v)
    if paint is None:
        fs = "\n".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in f)
    else:
        fs = "\n".join(f'     <triangle v1="{a}" v2="{b}" v3="{c}"' + (f' paint_seam="{p}"' if p else '') + '/>'
                        for (a, b, c), p in zip(f, paint))
    return f"    <mesh>\n     <vertices>\n{vs}\n     </vertices>\n     <triangles>\n{fs}\n     </triangles>\n    </mesh>\n"


def write_project(path, printer, items, process_over, filament_over, title="", plate_name="", thumb_png=None,
                  filament=None, obj_settings=None, layer_profiles=None, seam_paint=None, machine_over=None,
                  colour="#F2F2F2", designer="3D MAKER (Claude) para Matheus", pauses=None, pause_gcode="M400 U1",
                  extra_parts=None, license="", date="2026-11-15", description=None):
    """items: lista de (stl, nome, [(x, y), ...]) -> um objeto por STL, uma instância por posição
    obj_settings: {nome: {chave: valor}} (configuração por objeto, ex. borda diferente por peça)
    layer_profiles: {nome: [(z_min, z_max, h[, {opção: valor}]), ...]} faixas de altura de camada (Metadata/layer_config_ranges.xml;
                    testado no Bambu 2.8 CLI — o layer_heights_profile.txt é ignorado pelo fatiador de linha de comando)
    pauses: lista de alturas (print_z) da PRIMEIRA camada impressa depois da pausa — a pausa acontece antes dela
            (Metadata/custom_gcode_per_layer.xml, tipo 1 = PausePrint, G-code da máquina "M400 U1").
            Ex.: bolso de ímã que termina em z = 4,4 com camada 0,2 -> pauses=[4.6].
    extra_parts: {nome: [(stl, nome_da_peça, subtipo, {chave: valor}), ...]} peças a mais DENTRO do mesmo objeto, no mesmo
                 referencial do STL principal; subtipo = normal_part | support_blocker | support_enforcer | modifier_part | negative_part"""
    cfg, mach = project_config(printer, process_over, filament_over, filament, machine_over, colour)
    obj_settings = obj_settings or {}
    layer_profiles = layer_profiles or {}
    lh_lines = []
    U = lambda: str(uuid.uuid4())
    extra_parts = extra_parts or {}
    zf = zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9)
    zf.writestr("[Content_Types].xml",
                '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
                ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
                ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
                ' <Default Extension="png" ContentType="image/png"/>\n'
                ' <Default Extension="gcode" ContentType="text/x.gcode"/>\n</Types>\n')
    rels = ['<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>']
    if thumb_png:
        rels.append(' <Relationship Target="/Metadata/plate_1.png" Id="rel-2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/>')
    rels.append('</Relationships>\n')
    zf.writestr("_rels/.rels", "\n".join(rels))

    objs, build, sub_rels, ms_objs, ms_inst, assemble = [], [], [], [], [], []
    next_id = 1
    for oi, (stl, name, poss) in enumerate(items):
        t = carrega(stl)                      # funde vértices (STL é "sopa" de triângulos; o fatiador precisa da malha indexada)
        assert t.is_watertight and t.is_volume, f"{stl}: malha aberta"
        c = (t.bounds[0] + t.bounds[1]) / 2
        zb = float(t.bounds[0][2])
        t.apply_translation([-c[0], -c[1], -zb])   # centro em XY, base em z = 0
        extras = []
        for (stl2, pname, sub, pcfg) in extra_parts.get(name, []):
            t2 = carrega(stl2); assert t2.is_watertight, f"{stl2}: malha aberta"
            t2.apply_translation([-c[0], -c[1], -zb]); extras.append((t2, pname, sub, pcfg, stl2))
        mesh_id = next_id; extra_ids = [next_id + 1 + k for k in range(len(extras))]; obj_id = next_id + 1 + len(extras)
        next_id = obj_id + 1
        fname = f"3D/Objects/object_{oi + 1}.model"
        zf.writestr(fname,
                    f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
                    f' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
                    f'  <object id="{mesh_id}" p:UUID="{U()}" type="model">\n{_mesh_xml(t, seam_paint(name, t) if seam_paint else None)}  </object>\n'
                    + "".join(f'  <object id="{eid}" p:UUID="{U()}" type="model">\n{_mesh_xml(e[0])}  </object>\n' for eid, e in zip(extra_ids, extras))
                    + f' </resources>\n <build/>\n</model>\n')
        sub_rels.append(f' <Relationship Target="/{fname}" Id="rel-{oi + 1}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>')
        objs.append(f'  <object id="{obj_id}" p:UUID="{U()}" type="model">\n   <components>\n'
                    f'    <component p:path="/{fname}" objectid="{mesh_id}" p:UUID="{U()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n'
                    + "".join(f'    <component p:path="/{fname}" objectid="{eid}" p:UUID="{U()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n' for eid in extra_ids)
                    + f'   </components>\n  </object>')
        extra = "".join(f'    <metadata key="{k}" value="{v}"/>\n' for k, v in obj_settings.get(name, {}).items())
        if name in layer_profiles:
            rg = "".join(f'  <range min_z="{r[0]:.3f}" max_z="{r[1]:.3f}">\n   <option opt_key="extruder">0</option>\n'
                         f'   <option opt_key="layer_height">{r[2]}</option>\n'
                         + "".join(f'   <option opt_key="{k}">{v}</option>\n' for k, v in (r[3] if len(r) > 3 else {}).items())
                         + '  </range>\n' for r in layer_profiles[name])
            lh_lines.append(f' <object id="{oi + 1}">\n{rg} </object>')
        ms_objs.append(f'  <object id="{obj_id}">\n    <metadata key="name" value="{name}"/>\n    <metadata key="extruder" value="1"/>\n' + extra +
                       f'    <part id="{mesh_id}" subtype="normal_part">\n      <metadata key="name" value="{name}"/>\n'
                       f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                       f'      <metadata key="source_file" value="{os.path.basename(stl)}"/>\n'
                       f'      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="0"/>\n'
                       f'      <metadata key="source_offset_x" value="0"/>\n      <metadata key="source_offset_y" value="0"/>\n'
                       f'      <metadata key="source_offset_z" value="0"/>\n'
                       f'      <mesh_stat edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                       f'    </part>\n'
                       + "".join(f'    <part id="{eid}" subtype="{sub}">\n      <metadata key="name" value="{pname}"/>\n'
                                 f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                                 f'      <metadata key="source_file" value="{os.path.basename(stl2)}"/>\n'
                                 f'      <metadata key="source_object_id" value="0"/>\n      <metadata key="source_volume_id" value="{k + 1}"/>\n'
                                 f'      <metadata key="source_offset_x" value="0"/>\n      <metadata key="source_offset_y" value="0"/>\n'
                                 f'      <metadata key="source_offset_z" value="0"/>\n'
                                 + "".join(f'      <metadata key="{kk}" value="{vv}"/>\n' for kk, vv in pcfg.items())
                                 + f'      <mesh_stat edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                                 f'    </part>\n' for k, (eid, (t2, pname, sub, pcfg, stl2)) in enumerate(zip(extra_ids, extras)))
                       + '  </object>')
        for ii, (x, y) in enumerate(poss):
            tr = f"1 0 0 0 1 0 0 0 1 {x:.4f} {y:.4f} 0"
            build.append(f'  <item objectid="{obj_id}" p:UUID="{U()}" transform="{tr}" printable="1"/>')
            ms_inst.append(f'    <model_instance>\n      <metadata key="object_id" value="{obj_id}"/>\n'
                           f'      <metadata key="instance_id" value="{ii}"/>\n      <metadata key="identify_id" value="{100 + len(ms_inst)}"/>\n'
                           f'    </model_instance>')
            assemble.append(f'   <assemble_item object_id="{obj_id}" instance_id="{ii}" transform="{tr}" offset="0 0 0" />')

    zf.writestr("3D/_rels/3dmodel.model.rels",
                '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
                + "\n".join(sub_rels) + "\n</Relationships>\n")
    md = {"Application": f"BambuStudio-{APP_VERSION}", "BambuStudio:3mfVersion": "1", "Title": title,
          "Designer": designer, "Description": description or title, "Copyright": "", "License": license,
          "CreationDate": date, "ModificationDate": date, "Origin": ""}
    mdx = "\n".join(f' <metadata name="{k}">{v}</metadata>' for k, v in md.items())
    zf.writestr("3D/3dmodel.model",
                f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n{mdx}\n'
                f' <resources>\n' + "\n".join(objs) + f'\n </resources>\n <build p:UUID="{U()}">\n' + "\n".join(build)
                + "\n </build>\n</model>\n")
    plate = (f'  <plate>\n    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value="{plate_name}"/>\n'
             f'    <metadata key="locked" value="false"/>\n' + ("    <metadata key=\"thumbnail_file\" value=\"Metadata/plate_1.png\"/>\n" if thumb_png else "")
             + "\n".join(ms_inst) + "\n  </plate>")
    zf.writestr("Metadata/model_settings.config",
                '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n' + "\n".join(ms_objs) + "\n" + plate
                + "\n  <assemble>\n" + "\n".join(assemble) + "\n  </assemble>\n</config>\n")
    zf.writestr("Metadata/project_settings.config", json.dumps(cfg, indent=4, ensure_ascii=False))
    zf.writestr("Metadata/slice_info.config",
                '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n  <header>\n'
                '    <header_item key="X-BBL-Client-Type" value="slicer"/>\n'
                f'    <header_item key="X-BBL-Client-Version" value="{APP_VERSION}"/>\n  </header>\n</config>\n')
    if lh_lines:
        zf.writestr("Metadata/layer_config_ranges.xml",
                    '<?xml version="1.0" encoding="utf-8"?>\n<objects>\n' + "\n".join(lh_lines) + "\n</objects>\n")
    if pauses:
        lay = "\n".join(f'<layer top_z="{z:.4g}" type="1" extruder="1" color="" extra="" gcode="{pause_gcode}"/>' for z in sorted(pauses))
        zf.writestr("Metadata/custom_gcode_per_layer.xml",
                    '<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n<plate>\n<plate_info id="1"/>\n'
                    + lay + '\n<mode value="SingleExtruder"/>\n</plate>\n</custom_gcodes_per_layer>\n')
    if thumb_png:
        zf.write(thumb_png, "Metadata/plate_1.png")
    zf.close()
    return cfg, mach
