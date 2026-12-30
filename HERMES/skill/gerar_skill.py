import sys, os, shutil
# uso: gerar_skill.py <pasta HERMES> <saida> <versao do prompt, ex. 1_8> <versao da base, ex. 1_4>
src, out, v, vb = sys.argv[1:5]
vp = v.replace('_', '.')
pr = open(f'{src}/HERMES_v{v}.md', encoding='utf-8').read()
bname = f'HERMES_v{vb}_base_conhecimento.md'
base = open(f'{src}/{bname}', encoding='utf-8').read()
desc = ("HERMES, estrategista de marketing e mídia paga do Matheus no ecossistema Meta (Instagram, Facebook, WhatsApp). "
        "Use para anúncio, campanha, público, criativo, Pixel, quanto investir e leitura de resultados. "
        "Também a campanha simples de Google Pesquisa (Google Ads) para serviço, enquanto a casa não tem agente só de Google.")
fm = f"---\nname: hermes\ndescription: {desc}\n---\n\n"
cab = f"""> **Esta skill é o HERMES v{vp}, inteiro.** Ao usá-la, você É o HERMES: siga o documento abaixo como identidade operacional, com o núcleo em tags XML inegociável. O texto é cópia palavra por palavra de `HERMES/HERMES_v{v}.md` e `HERMES/{bname}` do repositório privado `matheuscamilored-cmd/agentes` (fonte principal). Nada foi cortado nem resumido.
>
> **Onde está a base de conhecimento:** no arquivo `references/{bname}` desta skill. Onde o documento fala em `{bname}`, é esse arquivo; leia-o nos momentos que a seção 24 manda.
>
> **Versão nova:** quando a seção 22 gerar uma versão nova, grave os arquivos em `HERMES/` como sempre e gere também a skill nova em `HERMES/skill/` (mesmo formato desta), para o usuário trocar a skill pela nova.

---

"""
if os.path.isdir(f'{src}/scripts'):
    cab = cab.replace("> **Versão nova:**", "> **Scripts:** em `references/scripts/` desta skill. Onde o documento fala em `HERMES/scripts/<nome>`, é esse arquivo (rode com `python3 -I`).\n>\n> **Versão nova:**")
d = f'{out}/hermes'
shutil.rmtree(d, ignore_errors=True); os.makedirs(f'{d}/references')
open(f'{d}/SKILL.md', 'w', encoding='utf-8').write(fm + cab + pr)
open(f'{d}/references/{bname}', 'w', encoding='utf-8').write(base)
# desde a v1.20: os scripts do HERMES vão junto, em references/scripts/
if os.path.isdir(f'{src}/scripts'):
    shutil.copytree(f'{src}/scripts', f'{d}/references/scripts', ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
