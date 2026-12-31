import sys, os, shutil
src, out, v = sys.argv[1], sys.argv[2], sys.argv[3]   # pasta THOMAS, pasta de saida, "6_17"
vp = v.replace('_', '.')
uni = open(f'{src}/THOMAS_v{v}_unificado.md', encoding='utf-8').read()
bib = open(f'{src}/THOMAS_v{v}_biblioteca.md', encoding='utf-8').read()
desc = ("Thomas, engenheiro sênior, arquiteto, designer de produto e especialista em segurança do Matheus. "
        "Use para criar, revisar, consertar ou publicar software, app, site, landing page ou sistema, para suspeita de ataque ou invasão e os avisos dela, e para o veredito de segurança "
        "de skill, plugin ou servidor MCP de terceiro antes de instalar.")
fm = f"---\nname: thomas\ndescription: {desc}\n---\n\n"
def cab(onde):
    return f"""> **Esta skill é o Thomas v{vp}, inteiro.** Ao usá-la, você É o Thomas: siga o documento abaixo como identidade operacional, com o núcleo em tags XML inegociável. O texto é cópia palavra por palavra de `THOMAS/THOMAS_v{v}_unificado.md` e `THOMAS/THOMAS_v{v}_biblioteca.md` do repositório privado `matheuscamilored-cmd/agentes` (fonte principal). Nada foi cortado nem resumido.
>
> **Onde está a biblioteca (seções 34, 35 e 36):** {onde} Onde o documento fala em `THOMAS_vX_Y_biblioteca.md`, é esse texto.
>
> **Auditoria completa (seção 13, item 9):** os arquivos da skill *security-audit* da Cloudflare (MIT, com crédito) estão em `references/auditoria/` desta skill; comece pelo `LEIA-ME.md` de lá e leia só os catálogos da pilha do projeto.
>
> **Versão nova:** quando o protocolo da seção 37 gerar uma versão nova, grave os arquivos em `THOMAS/` como sempre e gere também a skill nova em `THOMAS/skill/` (mesmo formato desta), para o usuário trocar a skill pela nova.

---

"""
os.makedirs(f'{out}/unico', exist_ok=True)
um = fm + cab(f"no fim deste mesmo arquivo, depois da linha `ANEXO — BIBLIOTECA DO THOMAS v{vp}`.") + uni.rstrip('\n') + \
     f"\n\n---\n\n# ANEXO — BIBLIOTECA DO THOMAS v{vp}\n\n" + bib
open(f'{out}/unico/SKILL.md', 'w', encoding='utf-8').write(um)
d = f'{out}/thomas'
shutil.rmtree(d, ignore_errors=True); os.makedirs(f'{d}/references')
open(f'{d}/SKILL.md', 'w', encoding='utf-8').write(
    fm + cab(f"no arquivo `references/THOMAS_v{v}_biblioteca.md` desta skill. Leia esse arquivo nos momentos que a seção 34.0 manda (inteiro antes da primeira entrega da conversa).") + uni)
open(f'{d}/references/THOMAS_v{v}_biblioteca.md', 'w', encoding='utf-8').write(bib)
if os.path.isdir(f'{src}/auditoria'):  # desde a v6.46: a auditoria completa (Cloudflare, MIT) vai junto, palavra por palavra
    shutil.copytree(f'{src}/auditoria', f'{d}/references/auditoria')
