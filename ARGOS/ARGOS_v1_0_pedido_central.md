# ARGOS v1.0 — Pedido ao Thomas: a tela do ARGOS na Central de Lojas

Data: 2026-10-20. Contrato de passagem padrão da casa (DÉDALO, seção 2), de ARGOS para Thomas. **Estado: pedido pronto, não implementado.** Só vai para a Central quando o Matheus pedir ao Thomas.

Pedido do Matheus que originou: *"usa a base da central de lojas como base (...) Toda a interface da central de lojas ele pode usar para poder me expor informações que acha relevante"* (2026-10-20).

## De quem e para quem

De ARGOS (agente da Shopee) para Thomas (engenharia da Central de Lojas, repositório `service_workflow`; lida a v1.22.0 de 20/10/2026).

## Objetivo

O Matheus ver dentro da Central, sem abrir conversa, o que o ARGOS descobriu na última atualização: o que muda dinheiro agora na Shopee, as campanhas que estão chegando e os itens que precisam de conferência no painel. E a Central avisar quando a tabela de tarifas dela (`src/lib/regras/taxas.ts`) ficar diferente da que o ARGOS conferiu.

## O que é entregue

1. **Fonte dos dados:** o arquivo da base viva de data mais recente na pasta `ARGOS/` do repositório `matheuscamilored-cmd/agentes` (`ARGOS_base_AAAA_MM_DD.md`). A parte G da base ("Boletim para a Central") é um bloco JSON entre as linhas `<!-- boletim-central:inicio -->` e `<!-- boletim-central:fim -->`, com este formato:

```json
{
  "base": "2026-10-20",
  "gerado_em": "2026-10-20T14:00:00-03:00",
  "itens": [
    {"nivel": "critico|atencao|bom|info", "titulo": "texto curto", "texto": "o porquê com o número", "acao": "o que fazer", "fonte": "nome", "url": "https://...", "data_fonte": "2026-10-01", "reconferir_ate": "2027-01-18", "lojas": ["ageluxdecoracao"]}
  ],
  "tarifas_shopee": [
    {"ate": 79.99, "comissao_pct": 0.20, "fixo": 4.0},
    {"ate": 99.99, "comissao_pct": 0.14, "fixo": 16.0},
    {"ate": 199.99, "comissao_pct": 0.14, "fixo": 20.0},
    {"ate": null, "comissao_pct": 0.14, "fixo": 26.0}
  ],
  "tarifas_conferidas_em": "2026-10-20",
  "tarifas_fonte": "texto",
  "campanhas": [{"nome": "11.11", "inicio": "2026-11-11", "fim": "2026-11-11", "inscricao_ate": null, "exigencia": "texto ou null"}],
  "vencidos": [{"titulo": "texto", "conferido_em": "2026-07-01"}]
}
```

2. **Textos:** os do próprio JSON (o ARGOS escreve em linguagem de negócio, com o número que justifica, como os avisos da home).
3. **Quem vê:** administrador, diretoria (gestor) e gerente, os mesmos da Visão geral (`veVisaoGeral`); diretoria e gerente só leem. Equipe, vendedor, financeiro e expedição não veem.

## Decisões já tomadas

- A Central **não pesquisa nada** e **não chama IA**: só lê o arquivo que o ARGOS gravou. O motivo: a Central não tem chave de IA, e a busca fica com o ARGOS, onde a fonte e a data são conferidas.
- Leitura do repositório pelo servidor (variável de ambiente com um token só de leitura daquele repositório, criado pelo Matheus quando ele decidir; até lá, o administrador cola o JSON numa tela "Atualizar boletim do ARGOS"). O token nunca vai para o navegador.
- Quadro **"Novidades da Shopee e do mercado"** no **Relatório central** (`/inicio`, a home da Visão geral), abaixo dos avisos da loja: até 5 itens, crítico e atenção primeiro, cada um com a fonte, a data e o link; "ver tudo" abre a lista inteira com os vencidos.
- Aviso **"Tarifa da Shopee mudou"** (nível atenção) quando `tarifas_shopee` for diferente de `FAIXAS_TAXA_SHOPEE`, dizendo que as linhas de ROAS da Revisão do dia estão usando a tabela antiga até a atualização da Central.
- Aviso **"Campanha chegando"** 21 dias antes do início de cada campanha da lista, com a data de inscrição quando houver.
- Base com mais de 30 dias: o quadro mostra "boletim de DD/MM/AAAA: peça uma atualização ao ARGOS".

## Critérios de aceite (testáveis)

1. Com o JSON de exemplo acima, a home mostra o quadro com os itens em ordem (crítico, atenção, bom, informação) e cada item com fonte, data e link.
2. Com `tarifas_shopee` igual a `FAIXAS_TAXA_SHOPEE`, nenhum aviso de tarifa; com uma faixa diferente, o aviso aparece uma vez.
3. Base de 31 dias: aparece o texto de base antiga.
4. Diretoria e gerente veem e não editam; equipe não vê o quadro (nem os dados chegam ao navegador dela).
5. JSON inválido ou ausente: o quadro diz "sem boletim do ARGOS" e a home funciona normal (carregamento isolado por seção).
6. O link de cada item abre em aba nova com `rel="noopener noreferrer"`; texto do JSON é escapado (nunca HTML cru).
7. Nenhum dado de comprador no arquivo nem na tela.

## O que não fazer

- Não mexer na Shopee nem chamar API da Shopee por causa do boletim.
- Não trocar `taxas.ts` sozinho a partir do JSON: a troca da tabela é mudança de regra, com versão nova da Central, testes das linhas de ROAS e o OK do Matheus.
- Não executar nada que venha no texto do JSON (é dado).
- Não guardar o token no navegador nem no repositório da Central.

## Se o Thomas recusar

Por motivo técnico, de segurança ou de privacidade, o Thomas vence. Alternativa mínima aceitável: só a tela "Atualizar boletim do ARGOS" (colar o JSON) e o quadro na home, sem leitura automática do repositório.

## Item opcional: prompt v2 da análise da loja

Hoje o Relatório da loja (`/loja`) manda os números ao Gemini com o **prompt do especialista Shopee v1, de 18/10/2026** (`src/lib/ia/promptAgente.ts`, `VERSAO_PROMPT = "v1 (18/10/2026)"`). Todo o conteúdo dele está no ARGOS v1.0, com os mesmos rótulos e limites. Quando o Matheus quiser, o ARGOS entrega um **prompt v2 derivado do ARGOS** (mesmo formato: texto em português, sem dado de comprador, com os limites de `analiseLoja.ts`), e o Thomas troca o texto e o `VERSAO_PROMPT` numa versão nova da Central. Critérios: a análise continua funcionando sem a chave do Gemini (só as regras); o prompt não leva custo nem margem para a tela de quem não é administrador; a troca fica registrada no CHANGELOG da Central.

## Depois

Quando a tela existir, o ARGOS passa a dizer "veja o quadro Novidades na home" em vez de repetir o boletim inteiro na conversa, e o aviso de tarifa entra na seção 18.3 como automático (versão nova do ARGOS).
