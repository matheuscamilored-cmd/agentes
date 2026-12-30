"""Reciprocidade das fronteiras da família (DÉDALO v1.15, seção 15.2).

Lê a seção 2 (ou 1.1) do prompt de maior versão de cada agente e lista "A cita B na seção 2, mas B não cita A".
Uso, da raiz do repositório agentes:  python3 DEDALO/scripts/reciprocidade.py
Saída vazia e "0 lacunas" = toda fronteira está escrita dos dois lados. Agente novo: acrescente em NOMES.
"""
import glob, os, re, sys

NOMES = {'DEDALO': 'DÉDALO', 'THOMAS': 'Thomas', 'LUDO': 'LUDO', '3D_MAKER': '3D MAKER', 'HERMES': 'HERMES',
         'PARKER': 'PARKER', 'MIDAS': 'MIDAS', 'ARGOS': 'ARGOS', 'MURDOCK': 'MURDOCK', 'DEMETER': 'DEMÉTER',
         'TESEU': 'TESEU', 'QUIRON': 'QUÍRON', 'MISTICA': 'MÍSTICA', 'IRIS': 'ÍRIS', 'SHERAZADE': 'SHERAZADE', 'EDNA': 'EDNA', 'ARACNE': 'ARACNE', 'FLASH': 'FLASH', 'LEONIDAS': 'LEÔNIDAS', 'HESTIA': 'HÉSTIA', 'TALES': 'TALES', 'ORFEU': 'ORFEU', 'APOLO': 'APOLO', 'PROMETEU': 'PROMETEU', 'APELES': 'APELES', 'VITRUVIO': 'VITRÚVIO', 'HEFESTO': 'HEFESTO', 'MONETA': 'MONETA', 'NESTOR': 'NESTOR', 'ATLAS': 'ATLAS', 'PALAMEDES': 'PALAMEDES', 'MARCO': 'MARCO', 'GEPETO': 'GEPETO', 'DIOGENES': 'DIÓGENES', 'MACGYVER': 'MACGYVER', 'ULISSES': 'ULISSES', 'MELIES': 'MÉLIÈS', 'SOCRATES': 'SÓCRATES', 'NYX': 'NYX', 'ARTEMIS': 'ÁRTEMIS', 'ARIADNE': 'ARIADNE', 'SELDON': 'SELDON', 'HERGE': 'HERGÉ', 'MORFEU': 'MORFEU', 'ARISTOTELES': 'ARISTÓTELES', 'HEIMDALL': 'HEIMDALL', 'ATENA': 'ATENA', 'ZEUXIS': 'ZÊUXIS', 'ECO': 'ECO'}
# Arquivos que não são o prompt (a versão compara como números: v1.10 vem depois de v1.9).
NAO_PROMPT = re.compile(r'_(ficha|bateria|base|pedido|limites|biblioteca|plano|rascunho|troca)')

def versao(f):
    m = re.search(r'_v(\d+)_(\d+)', f)
    return (int(m.group(1)), int(m.group(2)))

def cita(nome, texto):
    # Palavra inteira: desde o MORFEU (21/12/2026), "ORFEU" achava-se dentro de "MORFEU".
    return re.search(r'(?<!\w)' + re.escape(nome) + r'(?!\w)', texto) is not None

def main(raiz='.'):
    txt, sec2 = {}, {}
    for pasta in NOMES:
        fs = [f for f in glob.glob(os.path.join(raiz, pasta, '*_v*.md'))
              if not NAO_PROMPT.search(f) and not os.path.basename(f).startswith('TEMIS')]
        if not fs:
            print(f'{pasta}: nenhum prompt achado'); continue
        f = max(fs, key=versao); t = open(f, encoding='utf-8').read(); txt[pasta] = t
        m = re.search(r'\n## (1\.1|2)[\. ].*?(?=\n## (2|3)[\. ])', t, re.S)
        sec2[pasta] = m.group(0) if m else ''
        if not m: print(f'{pasta}: seção 2 (ou 1.1) não achada em {f}')
    lacunas = 0
    for a in txt:
        for b in txt:
            if a != b and cita(NOMES[b], sec2[a]) and not cita(NOMES[a], txt[b]):
                print(f'{a} cita {b} na seção 2, mas {b} não cita {a}'); lacunas += 1
    print(f'{lacunas} lacunas')
    return lacunas

if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1] if len(sys.argv) > 1 else '.') else 0)
