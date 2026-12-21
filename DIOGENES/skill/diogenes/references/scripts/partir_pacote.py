"""Parte um pacote grande de fora em pedaços que a conferência lê inteiros (DIÓGENES v1.3, seção 11.2.1).

Regra do Matheus (21/12/2026): "os grandes de mais para ler não pode ser descartados". O `buscar_skills.py conferir`
para em 400 arquivos ou 25 MB e dá BLOQUEAR sem ler o resto; este script copia só o TEXTO do pacote para partes de
até 350 arquivos e 20 MB, e cada parte passa pela conferência inteira.

uso:  python3 -I DIOGENES/scripts/partir_pacote.py <pasta do pacote> <pasta nova das partes> [--max-arquivos 350] [--max-mb 20]
      python3 -I DIOGENES/scripts/partir_pacote.py --testar

- Lê sem executar nada. Não segue atalho (symlink), pula a pasta .git, copia só arquivo de texto (lista TEXTO e NOMES).
- Arquivo de texto acima de 300 KB não é copiado: vai para `fora.txt`, com o motivo, para a leitura na linha (11.3).
- A pasta das partes tem de ser nova (ou vazia); grava p01/, p02/... e `partes.txt` com os comandos da conferência.
- Binário, imagem, vídeo e pacote dentro do pacote ficam de fora e entram em `fora.txt`: não são lidos, então
  nada que dependa deles pode ser instalado; a ideia escrita no texto continua aproveitável (11.9).
"""
import os, re, shutil, sys, tempfile

TEXTO = re.compile(r'\.(md|markdown|txt|rst|py|js|mjs|cjs|ts|tsx|jsx|json|jsonc|ya?ml|toml|ini|cfg|conf|sh|bash|zsh|ps1|psm1|'
                   r'bat|cmd|html?|css|scss|xml|svg|srt|vtt|csv|tsv|sql|lua|rb|go|rs|java|kt|swift|php|r)$', re.I)
NOMES = {'LICENSE', 'LICENCE', 'COPYING', 'NOTICE', 'Makefile', 'Dockerfile', 'SKILL.md', 'CLAUDE.md', 'AGENTS.md'}
MAX_TEXTO = 300 * 1024


def eh_texto(nome):
    return bool(TEXTO.search(nome)) or nome in NOMES or (nome.startswith('.') and nome not in ('.DS_Store',))


def listar(origem):
    """Devolve (copiar, fora): copiar = [(relativo, bytes)], fora = [(relativo, motivo)]."""
    copiar, fora = [], []
    for raiz, pastas, arquivos in os.walk(origem, followlinks=False):
        for p in list(pastas):
            cheio = os.path.join(raiz, p)
            if p == '.git':
                pastas.remove(p)
            elif os.path.islink(cheio):
                pastas.remove(p)
                fora.append((os.path.relpath(cheio, origem) + '/', 'atalho de pasta (não seguido)'))
        for f in arquivos:
            cheio = os.path.join(raiz, f)
            rel = os.path.relpath(cheio, origem)
            if os.path.islink(cheio):
                fora.append((rel, 'atalho (não seguido)'))
            elif not eh_texto(f):
                fora.append((rel, 'não é texto (não lido)'))
            else:
                tam = os.path.getsize(cheio)
                if tam > MAX_TEXTO:
                    fora.append((rel, f'texto acima de 300 KB ({tam // 1024} KB): ler na linha'))
                else:
                    copiar.append((rel, tam))
    copiar.sort(); fora.sort()
    return copiar, fora


def partir(origem, destino, max_arquivos=350, max_bytes=20 * 1024 * 1024):
    origem = os.path.abspath(origem); destino = os.path.abspath(destino)
    if not os.path.isdir(origem):
        raise SystemExit(f'pasta do pacote não existe: {origem}')
    if destino == origem or destino.startswith(origem + os.sep):
        raise SystemExit('a pasta das partes não pode ficar dentro do pacote')
    if os.path.exists(destino) and os.listdir(destino):
        raise SystemExit(f'a pasta das partes tem de ser nova ou vazia: {destino}')
    copiar, fora = listar(origem)
    partes, atual, tam = [], [], 0
    for rel, b in copiar:
        if atual and (len(atual) >= max_arquivos or tam + b > max_bytes):
            partes.append(atual); atual, tam = [], 0
        atual.append(rel); tam += b
    if atual:
        partes.append(atual)
    for n, lista in enumerate(partes, 1):
        for rel in lista:
            alvo = os.path.join(destino, f'p{n:02d}', rel)
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            shutil.copyfile(os.path.join(origem, rel), alvo, follow_symlinks=False)
    os.makedirs(destino, exist_ok=True)
    with open(os.path.join(destino, 'fora.txt'), 'w', encoding='utf-8') as fh:
        for rel, motivo in fora:
            fh.write(f'{rel}\t{motivo}\n')
    with open(os.path.join(destino, 'partes.txt'), 'w', encoding='utf-8') as fh:
        for n, lista in enumerate(partes, 1):
            fh.write(f'p{n:02d}: {len(lista)} arquivos\n')
            fh.write(f'  python3 -I DIOGENES/scripts/buscar_skills.py conferir {os.path.join(destino, f"p{n:02d}")} '
                     f'--origem <dono/repositório> --json {os.path.join(destino, f"p{n:02d}.json")}\n')
    return partes, fora


def testar():
    falhas, total = 0, 0
    def ok(cond, nome):
        nonlocal falhas, total
        total += 1
        if not cond:
            falhas += 1; print('FALHA:', nome)
    with tempfile.TemporaryDirectory() as t:
        pac = os.path.join(t, 'pacote'); os.makedirs(os.path.join(pac, 'docs')); os.makedirs(os.path.join(pac, '.git'))
        for i in range(9):
            open(os.path.join(pac, 'docs', f'a{i}.md'), 'w').write('texto ' * 10)
        open(os.path.join(pac, 'SKILL.md'), 'w').write('---\nname: x\n---\n')
        open(os.path.join(pac, '.git', 'config'), 'w').write('[core]\n')
        open(os.path.join(pac, 'foto.png'), 'wb').write(b'\x89PNG' + b'\0' * 50)
        open(os.path.join(pac, 'grande.json'), 'w').write('x' * (MAX_TEXTO + 10))
        try:
            os.symlink('/etc/passwd', os.path.join(pac, 'atalho.md'))
            os.symlink('/etc', os.path.join(pac, 'pasta_atalho'))
            tem_atalho = True
        except OSError:
            tem_atalho = False
        dest = os.path.join(t, 'partes')
        partes, fora = partir(pac, dest, max_arquivos=4)
        copiados = sum(len(p) for p in partes)
        ok(copiados == 10, f'10 textos copiados (veio {copiados})')
        ok(len(partes) == 3, f'3 partes de até 4 (veio {len(partes)})')
        ok(all(len(p) <= 4 for p in partes), 'nenhuma parte passa do limite')
        motivos = dict(fora)
        ok('foto.png' in motivos and 'não é texto' in motivos['foto.png'], 'binário fica de fora')
        ok('grande.json' in motivos and '300 KB' in motivos['grande.json'], 'texto grande fica de fora')
        ok(not any(r.startswith('.git') for p in partes for r in p), '.git não é copiado')
        if tem_atalho:
            ok('atalho.md' in motivos and not os.path.exists(os.path.join(dest, 'p01', 'atalho.md')), 'atalho de arquivo não é seguido')
            ok('pasta_atalho/' in motivos, 'atalho de pasta não é seguido')
        ok(os.path.exists(os.path.join(dest, 'partes.txt')) and 'conferir' in open(os.path.join(dest, 'partes.txt')).read(),
           'partes.txt traz o comando da conferência')
        try:
            partir(pac, dest); ok(False, 'recusa pasta das partes que não está vazia')
        except SystemExit:
            ok(True, '')
        try:
            partir(pac, os.path.join(pac, 'dentro')); ok(False, 'recusa partes dentro do pacote')
        except SystemExit:
            ok(True, '')
    print(f'partir_pacote --testar: {total - falhas} de {total}')
    return 1 if falhas else 0


def main(args):
    if args[:1] == ['--testar']:
        return testar()
    if len(args) < 2:
        print(__doc__); return 2
    max_arq, max_mb = 350, 20
    if '--max-arquivos' in args:
        max_arq = int(args[args.index('--max-arquivos') + 1])
    if '--max-mb' in args:
        max_mb = int(args[args.index('--max-mb') + 1])
    partes, fora = partir(args[0], args[1], max_arq, max_mb * 1024 * 1024)
    print(f'{sum(len(p) for p in partes)} arquivos de texto em {len(partes)} partes; {len(fora)} de fora (ver fora.txt).')
    print(f'Comandos da conferência em {os.path.join(os.path.abspath(args[1]), "partes.txt")}.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
