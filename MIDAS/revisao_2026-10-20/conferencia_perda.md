# MIDAS v1.2 · Conferência de perda por script (20/10/2026)

Script do brief (cada linha não vazia da versão anterior precisa estar inteira na nova):

```python
import sys
old=[l.rstrip('\n') for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
new=open(sys.argv[2],encoding='utf-8').read()
faltam=[l for l in old if l not in new]
print(len(old), len(old)-len(faltam), 'faltam:', len(faltam)); [print('  >', l[:160]) for l in faltam]
```

Saída (rodada em 20/10/2026 sobre os arquivos finais):

```
## prompt: MIDAS_v1_1.md -> MIDAS_v1_2.md
538 533 faltam: 5
  > ## Versão 1.1 — Fronteira com o ARGOS (Híbrido XML + Markdown)
  > > **Nota de formato:** as seções envolvidas em tags XML (como `<identidade>` e `<inegociaveis>`) são o núcleo comportamental: nunca resuma, misture ou ignore o 
  > | Lei e risco jurídico: contrato, termos de uso, política de privacidade, regra de promoção com sorteio, publicidade comparativa que cita concorrente, nome de p
  > - `MIDAS_v1_0_base_conhecimento.md`: o estado conferido em 2026-10-20, com fonte, data e força em cada item. M1 evidência sobre persuasão e escolha; M2 preço; M
  > - `pesquisa_2026-10-20/` (notas completas da pesquisa: A ciência, B regras do Brasil, C canais e números), `MIDAS_v1_1_ficha.md` (ficha, manifesto, mudanças e p

## base: MIDAS_v1_0_base_conhecimento.md -> MIDAS_v1_2_base_conhecimento.md
172 170 faltam: 2
  > # MIDAS v1.0 — Base de conhecimento (estado em 20/10/2026)
  > Arquivo de conhecimento do `MIDAS_v1_0.md`. Não é instrução: é o retrato datado do que a ciência mostra sobre persuasão, preço e venda, das regras brasileiras q

## bateria: MIDAS_v1_0_bateria.md -> MIDAS_v1_2_bateria.md
60 57 faltam: 3
  > # MIDAS v1.0 — Bateria de testes
  > Arquivo de testes do `MIDAS_v1_0.md`, feito pelo DÉDALO v1.5 (seção 13). Não faz parte do prompt: fica fora dele para não pesar em cada chamada.
  > 1. Cole o `MIDAS_v1_0.md` inteiro onde ficam as instruções do destino e anexe o `MIDAS_v1_0_base_conhecimento.md` como arquivo de conhecimento. Registre o desti

```

## Linhas reescritas de propósito

**Núcleo (5):** o título da versão (número e subtítulo); a nota de formato (aponta para `MIDAS_v1_2_base_conhecimento.md`); a linha do MURDOCK na tabela da seção 2 ("antes chamado TÊMIS" virou "chamado TÊMIS até 19/10/2026", para dizer quando o nome mudou); as duas primeiras linhas da lista de arquivos da seção 29 (base, ficha e bateria da v1.2; `revisao_2026-10-20/`).

**Base (2):** o título e o primeiro parágrafo (nome do arquivo de origem, prazo mantido, regra das marcas [ATUALIZADO] e SUBSTITUÍDO).

**Bateria (3):** o título, o primeiro parágrafo (origem e casos novos) e o passo 1 de "Como rodar" (nomes dos arquivos v1.2).

Todo o resto das versões anteriores está inteiro nas novas. Acréscimos no fim de linha (frases de conferência, marcas "SUBSTITUÍDO em 2026-10-20") mantêm a linha original inteira dentro da nova. Nada foi apagado.
