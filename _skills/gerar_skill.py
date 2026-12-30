"""Gera a skill do Claude de um agente da família, copiando os arquivos palavra por palavra.

uso:  python3 _skills/gerar_skill.py [SLUG ...]     (sem SLUG: todos de _skills/agentes.json)
Grava em <PASTA>/skill/<slug>/ (SKILL.md + references/) e confere que nenhuma linha se perdeu.
Para versão nova: troque "prompt" e "refs" do agente em agentes.json e rode de novo.
"""
import json, os, re, shutil, sys
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agentes = json.load(open(os.path.join(raiz, '_skills', 'agentes.json'), encoding='utf-8'))
pedidos = sys.argv[1:]
TEXTO = ('.md', '.py', '.mjs', '.js', '.json', '.txt', '.html', '.css', '.svg', '.csv', '.sql', '.sh', '.yml', '.yaml')
erro = False
for a in agentes:
    if pedidos and a['slug'] not in pedidos: continue
    pasta = os.path.join(raiz, a['pasta'])
    # limite do envio de skill no claude.ai: descrição com até 1024 caracteres e sem tag (sem '<')
    if len(a['desc']) > 1024 or '<' in a['desc']:
        print(f"{a['slug']:10} DESCRIÇÃO RECUSADA: {len(a['desc'])} caracteres (máximo 1024){' e tem <' if '<' in a['desc'] else ''}")
        erro = True; continue
    v = re.search(r'_v(\d+_\d+)\.md$', a['prompt']).group(1).replace('_', '.')
    prompt = open(os.path.join(pasta, a['prompt']), encoding='utf-8').read()
    if a['refs']:
        lista = ', '.join(f'`references/{r}`' for r in a['refs'])
        onde = (f"> **Arquivos de acompanhamento:** {lista}, nesta skill. Onde o documento fala nesses nomes, é o arquivo daqui; "
                "leia cada um nos momentos que o documento manda.\n>\n")
        origem = ' e '.join(f"`{a['pasta']}/{f}`" for f in [a['prompt']] + a['refs'])
    else:
        onde = ''
        origem = f"`{a['pasta']}/{a['prompt']}`"
    cab = (f"---\nname: {a['slug']}\ndescription: {a['desc']}\n---\n\n"
           f"> **Esta skill é o {a['nome']} v{v}, inteiro.** Ao usá-la, você É o {a['nome']}: siga o documento abaixo como identidade "
           f"operacional, com o núcleo em tags XML inegociável. O texto é cópia palavra por palavra de {origem} do repositório privado "
           f"`matheuscamilored-cmd/agentes` (fonte principal). Nada foi cortado nem resumido.\n>\n{onde}"
           f"> **Versão nova:** quando o documento gerar uma versão nova, grave os arquivos em `{a['pasta']}/` como sempre e gere também "
           f"a skill nova em `{a['pasta']}/skill/` (`_skills/gerar_skill.py`), para o usuário trocar a skill pela nova.\n\n---\n\n")
    d = os.path.join(pasta, 'skill', a['slug'])
    shutil.rmtree(d, ignore_errors=True); os.makedirs(os.path.join(d, 'references'))
    open(os.path.join(d, 'SKILL.md'), 'w', encoding='utf-8').write(cab + prompt)
    for r in a['refs']:  # pode ter subpasta (ex.: scripts/conferir_3mf_bambu.py)
        os.makedirs(os.path.dirname(os.path.join(d, 'references', r)), exist_ok=True)
        shutil.copyfile(os.path.join(pasta, r), os.path.join(d, 'references', r))
    if not a['refs']: os.rmdir(os.path.join(d, 'references'))
    # conferência: cada arquivo de origem inteiro, na ordem, no arquivo da skill
    pares = [(a['prompt'], 'SKILL.md')] + [(r, os.path.join('references', r)) for r in a['refs']]
    linhas = []
    for f, s in pares:
        if not f.endswith(TEXTO):  # binário (fonte, imagem): confere byte a byte
            ok = open(os.path.join(pasta, f), 'rb').read() == open(os.path.join(d, s), 'rb').read()
            erro |= not ok
            linhas.append(f"{f} {'bytes iguais' if ok else 'FALTA'}")
            continue
        fl = open(os.path.join(pasta, f), encoding='utf-8').read().splitlines()
        sl = open(os.path.join(d, s), encoding='utf-8').read().splitlines()
        ok = sl[len(sl) - len(fl):] == fl
        erro |= not ok
        linhas.append(f"{f} {len(fl)}/{len(fl) if ok else 'FALTA'}")
    print(f"{a['slug']:10} v{v:5}  " + ' | '.join(linhas))
sys.exit(1 if erro else 0)
