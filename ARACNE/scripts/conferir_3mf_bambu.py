"""Confere um projeto 3MF gerado por código antes de entregar (ARACNE v1.1, seção 15).

Repete as checagens que a TELA do Bambu Studio faz ao abrir um projeto e que a linha de comando NÃO faz.
Fatiar com `bambu-studio --slice` e dar retorno 0 não prova que o arquivo abre na tela: em 26/10/2026 a
feiticeira fatiou na linha de comando e, aberta na tela, deu "Invalid configuration file" e
"O arquivo não contém nenhum dado de geometria" (faltava `filament_self_index`).

Uso:  python3 conferir_3mf_bambu.py projeto.3mf [molde.3mf]
  molde.3mf = um projeto que o Bambu da própria pessoa salvou, para a mesma impressora (seção 12.1).
Termina com código 1 se achar um erro que impede abrir. Fontes: BambuStudio v02.08.02.61,
PresetBundle::load_config_file_config (src/libslic3r/PresetBundle.cpp) e PrintConfig.cpp.
"""
import json, re, sys, zipfile

PINTURA_OK = {'4', '8', '0C', '1C'}          # espaços 1 a 4 (seção 12.2); '2' e '6' travam o fatiador

# Chaves que o projeto de 1 filamento salvo pela pessoa não traz, mas que a 02.08.02.61 conhece
# (PrintConfig.cpp) e que o projeto com AMS precisa: purga, torre e mapa dos filamentos.
CHAVES_MULTICOR = {
    'filament_self_index', 'filament_map', 'curr_bed_type', 'prime_volume',
    'flush_into_infill', 'flush_into_objects', 'flush_into_support', 'flush_multiplier',
    'flush_volumes_matrix', 'flush_volumes_vector', 'wipe_tower_x', 'wipe_tower_y',
}


def conferir(caminho, molde=None):
    erros, avisos = [], []
    z = zipfile.ZipFile(caminho)
    nomes = set(z.namelist())
    for obrig in ('3D/3dmodel.model', 'Metadata/model_settings.config', 'Metadata/project_settings.config'):
        if obrig not in nomes:
            erros.append(f'falta {obrig}')
    objetos = [n for n in nomes if n.startswith('3D/Objects/') and n.endswith('.model')]
    if not objetos:
        erros.append('malha fora de 3D/Objects/ (o Bambu salva cada objeto lá)')
    if erros:
        return erros, avisos
    ms = z.read('Metadata/model_settings.config').decode('utf-8')
    if '<part id=' not in ms:
        erros.append('model_settings.config sem <part id=...>')
    if '<assemble>' not in ms:
        avisos.append('model_settings.config sem <assemble>')
    try:
        c = json.loads(z.read('Metadata/project_settings.config'))
    except Exception as e:
        return erros + [f'project_settings.config não é JSON válido: {e}'], avisos

    # 1. Número de filamentos: a tela conta pela filament_colour.
    n = len(c.get('filament_colour') or [])
    if n == 0:
        erros.append('filament_colour vazia: a tela diz "Invalid configuration file"')
        return erros, avisos

    # 2. A checagem que derrubou a feiticeira. Sem a chave, a tela usa o padrão [1] (PrintConfig.cpp).
    if 'extruder_variant_list' in c:
        indice = c.get('filament_self_index', ['1'])
        variante = c.get('filament_extruder_variant', [])
        if len(variante) != len(indice) or len(variante) < n:
            erros.append(f'filament_extruder_variant tem {len(variante)} valores e filament_self_index tem {len(indice)} '
                         f'(sem a chave, a tela usa [1]); com {n} filamentos os dois precisam de {n}: '
                         f'a tela diz "Invalid configuration file" e "não contém nenhum dado de geometria"')
        elif [str(x) for x in indice[:n]] != [str(i + 1) for i in range(n)]:
            avisos.append(f'filament_self_index fora de ordem: {indice}')

    # 3. Listas por filamento e listas de N+2 (processo, filamentos, impressora).
    for k in ('different_settings_to_system', 'inherits_group'):
        if k in c and len(c[k]) != n + 2:
            erros.append(f'{k} com {len(c[k])} valores; com {n} filamentos precisa de {n + 2}')
    for k in ('filament_settings_id', 'filament_ids', 'filament_map', 'filament_type'):
        if k in c and len(c[k]) != n:
            erros.append(f'{k} com {len(c[k])} valores; precisa de {n}')
    if 'flush_volumes_matrix' in c and len(c['flush_volumes_matrix']) != n * n:
        erros.append(f'flush_volumes_matrix com {len(c["flush_volumes_matrix"])} valores; precisa de {n * n}')
    if n > 1 and str(c.get('flush_into_objects', '0')) == '1':
        erros.append('flush_into_objects = 1 apaga a pintura em silêncio (seção 12.3)')
    if 'include' in c:
        erros.append('chave "include" (perfil do GitHub): a versão instalada não conhece')

    # 4. Chaves que o Bambu da pessoa não conhece (só com o molde salvo por ele).
    if molde:
        cm = json.loads(zipfile.ZipFile(molde).read('Metadata/project_settings.config'))
        fora = sorted(set(c) - set(cm) - CHAVES_MULTICOR)
        if fora:
            erros.append(f'chaves que o molde do Bambu dele não tem: {fora[:12]}')
        for k, v in cm.items():
            if isinstance(v, list) and len(v) == 1 and k.startswith('filament_') and isinstance(c.get(k), list) \
                    and len(c[k]) == 1 and n > 1 and k not in ('filament_self_index',):
                avisos.append(f'{k} ficou com 1 valor para {n} filamentos')

    # 5. Códigos de pintura por triângulo.
    usados = set()
    for o in objetos:
        usados |= set(re.findall(rb'paint_color="([0-9A-Fa-f]+)"', z.read(o)))
    usados = {u.decode() for u in usados}
    ruins = usados - PINTURA_OK
    if ruins:
        erros.append(f'códigos de pintura fora da tabela da seção 12.2: {sorted(ruins)}')
    return erros, avisos


if __name__ == '__main__':
    erros, avisos = conferir(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    for a in avisos:
        print('AVISO ', a)
    for e in erros:
        print('ERRO  ', e)
    print('NÃO ABRE NA TELA' if erros else 'OK: passa nas checagens da tela')
    sys.exit(1 if erros else 0)
