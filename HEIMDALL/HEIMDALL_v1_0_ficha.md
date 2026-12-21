# HEIMDALL v1.0 · Ficha, rodadas, revisão de segurança e pontos em aberto

Documento de apoio do `HEIMDALL_v1_0.md`. Não faz parte do prompt. Escrito pelo DÉDALO v1.42 em 21/12/2026.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | HEIMDALL, "o HEIMDALL" (agente 47; pasta `HEIMDALL`) |
| Missão | A confiabilidade dos sistemas do Matheus no tamanho de cada projeto: degraus que sobem com o sucesso, meta por jornada do cliente com orçamento de erro e política, sinais e alertas que só chamam para agir, Grafana Cloud Free conferido por script, incidente e pós-incidente sem culpa, trabalho braçal que vira automação |
| Público | O Matheus; o Thomas (o que subir), a MONETA (o que custa), o DÉDALO (o degrau no ciclo) |
| Entradas | Projeto e degrau, inventário (sites, rotinas, bancos), painel ou regra em JSON, números de incidente, prints |
| Saídas | Degrau com o motivo, `slo_modelo.md`, inventário com a cota, painel e regras em JSON conferidos, o que o Thomas sobe, passo a passo da tela, pós-incidente |
| Limites | Não cria conta, não liga plano pago, não instala nada, não roda SQL em produção, não vê chave, não escreve o código do conserto |
| Métrica de sucesso | Na mesa: `conferir_painel.py` e `cota.py` sem FALHA. No uso: o Matheus sabe da queda antes do cliente; alertas que tocam e pedem ação (nenhum ignorado 3 vezes); orçamento de erro conhecido em cada projeto do degrau 2 |
| Relação com outros agentes | Seção 2: Thomas, MONETA, MURDOCK, DIÓGENES, MACGYVER, TESEU, DÉDALO |

### Hipótese desta versão, como vamos saber, resultado (Método Enxuto, seção 11)

- **Hipótese:** com o degrau e o modelo prontos, o primeiro projeto do degrau 1 fica vigiado em uma conversa e em cerca de 1 h de tela do Matheus, sem custo e sem alerta à toa na primeira semana.
- **Como vamos saber:** a primeira vigia ligada (Holofote, se ele confirmar o degrau 1): quantos alertas tocaram, quantos pediam ação, e se alguma queda chegou antes pelo cliente.
- **Resultado:** sem dado ainda (nada ligado em 21/12/2026).

### Fronteira principal

| Agente | Faz | O HEIMDALL faz |
| :---- | :---- | :---- |
| Thomas | Código, banco, segurança, o conserto, o interruptor, o incidente de segurança | O que vigiar, a meta, os alertas, o painel de vigia, o incidente de disponibilidade |
| MONETA | O número do que custa | Leva o uso medido |
| MURDOCK | Parecer de dado de pessoa | Marca `[MURDOCK]`, painel sem pessoa |
| DIÓGENES | Conferência do `mcp-grafana` e de plugins | Só usa depois |
| DÉDALO | O Método Enxuto e o cardápio de quando dá certo | O degrau de confiabilidade é uma das opções |

### Ferramentas

| Ferramenta | Efeito | Quando | Limite e autorização |
| :---- | :---- | :---- | :---- |
| `scripts/conferir_painel.py` | Confere painel e regra em JSON | Antes de importar ou guardar | Nenhuma (lê só o arquivo, sem rede) |
| `scripts/cota.py` | Diz se cabe no grátis | Antes de ligar | Nenhuma |
| `scripts/orcamento.py` | Orçamento de erro e alertas por queima | Meta, revisão do mês | Nenhuma |
| Grafana Cloud Free | Vigia, painéis, alertas | Degrau 1 em diante | O Matheus cria a conta; pago só com o OK |
| `mcp-grafana` | O Claude lê o Grafana | Depois do DIÓGENES e do Thomas | Só leitura (`--disable-write`, conta de quem só vê) |
| Busca na web | Limite, preço, versão | Base vencida ou fato novo | Fonte e data anotadas |

## 2. Por que HEIMDALL

O vigia da ponte entre os mundos, que vê longe, ouve a grama crescer e só toca a corneta quando algo vem de verdade: é a regra do alerta. Conhecido pela cultura pop (Marvel), que a casa aceita desde 19/10/2026. "Hélios" foi descartado porque a voz do Matheus já escreveu "Aphelios" para o APELES. Ponto em aberto: o Matheus pode trocar.

## 3. Identidade visual

| Campo | Valor |
| :---- | :---- |
| Símbolo | A corneta do vigia (Gjallarhorn) deitada, com a linha do pulso saindo da boca dela e um ponto aceso no pico: o sinal que vira aviso |
| Cor de destaque | Ouro → azul-petróleo `#FFD166` → `#118AB2`, brilho `#FFD166` (o ouro da corneta e o azul da ponte) |
| Encosta em | Pelo ouro, no APOLO e no GEPETO; pelo azul, no ARGOS e no FLASH. Ninguém usa o par ouro → petróleo; o que distingue é a corneta com o pulso |
| Arquivos | `icones/heimdall.svg`, `.png` (512 px), `.ico` (256 a 16 px) e `HEIMDALL/heimdall.ico` |
| Função em uma frase | O vigia que só toca a corneta quando alguém precisa agir |

## 4. As rodadas (ver `rodadas/LEIA-ME.md`)

- **r1 a cota dos projetos:** vigiar tudo = 86% dos testes grátis (aviso); só quem dá certo = 60%. A regra do Matheus é a conta que fecha.
- **r2 o papel só leitura:** Postgres 16 local, `painel.rotinas` certa, sem ler conversas, sem gravar; `set role` não aplica o tempo limite, só o login.
- **r3 o painel oficial do Supabase:** 93 painéis, 0 FALHA, 56 AVISO: diagnóstico, não vigia.

## 5. Revisão de segurança (DÉDALO, no papel do Thomas até o parecer dele)

- Os três scripts são da casa, escritos nesta rodada. Nenhum código de fora foi copiado nem rodado: o `dashboard.json` do Supabase (MIT) foi baixado numa pasta de quarentena e só lido como JSON.
- Sem rede: nenhum script importa `urllib`, `requests` ou `socket`, nem chama processo. Leem o arquivo passado com `json.load` e escrevem só na saída padrão.
- O `papel_leitura.sql` só cria um papel sem herança, com `default_transaction_read_only`, `statement_timeout` de 5 s, 3 conexões e uso só do esquema `painel`; a senha do modelo é um marcador que obriga a troca. O Thomas confere antes de subir em qualquer projeto (como arquivo novo numerado).
- Pontos para o parecer do Thomas: (1) a visão `painel.rotinas` roda com o dono (postgres) e lê `cron.job` e `cron.job_run_details`, que podem ter o comando da rotina com segredo: a visão **não** expõe a coluna `command`, só nome, horário, estado e tempos; (2) a chave secreta do Supabase para as métricas fica só no cofre do Grafana Cloud.

## 6. Licenças e créditos

- Grafana (AGPL-3.0): usado como serviço, sem copiar nem mudar código.
- `supabase/supabase-grafana` (MIT): o painel entra como está, pelo botão do Supabase; nada copiado para o repositório.
- `grafana/mcp-grafana` e `grafana-infinity-datasource` (Apache-2.0): conferidos, nada copiado, nada instalado.
- SRE do Google (*Site Reliability Engineering*, *The Site Reliability Workbook*, CC BY-NC-ND 4.0): só as ideias, escritas do zero em português, com crédito; nenhum trecho traduzido ou colado. Os números do alerta por queima (2%, 5%, 10%; 14,4, 6 e 1; janela curta 1/12) são fatos do método, citados com a fonte.

## 7. Pontos em aberto

1. Confirmar o degrau de cada projeto (base viva, parte E): quem está no degrau 1 hoje?
2. Criar a conta grátis do Grafana Cloud (sem cartão) quando o primeiro projeto subir para o degrau 1.
3. Destino dos alertas: e-mail ou Telegram.
4. Trocar as estimativas do `cota.py` pelo uso medido na primeira semana.
5. O nome (o Matheus pode trocar).

## 8. Manifesto

`HEIMDALL/HEIMDALL_v1_0.md` (40935 bytes, 410 linhas, 27 seções, SHA-256 `53987f98bb4d31ca`), primeira versão; base viva `HEIMDALL_base_2026_12_21.md`; bateria `HEIMDALL_v1_0_bateria.md` (14 casos, não executada); scripts com 35 testes no `--testar` (conferir_painel 19, cota 7, orcamento 9), 0 falha. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.
