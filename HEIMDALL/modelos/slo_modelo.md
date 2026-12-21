# SLO · <projeto> · <data> · HEIMDALL v1.0

Degrau do projeto: <1 | 2 | 3> (seção 8). Quem confere: Thomas (consulta), MONETA (custo), o Matheus aprova.

| Jornada do cliente (como ele diz) | Sinal medido (SLI) | Bom quando | Meta (SLO) | Janela | Onde se lê |
| :---- | :---- | :---- | :---- | :---- | :---- |
| "Entrar e ver meus posts" | testes do site que passaram | resposta 200 em menos de 2 s | 99,5% | 30 dias | Synthetic Monitoring |
| "O post sai na hora marcada" | rotina do relógio que rodou no minuto | rodou e terminou `succeeded` | 99% | 30 dias | painel.rotinas |

**Orçamento de erro:** `python3 HEIMDALL/scripts/orcamento.py --slo <meta> --alertas` → <minutos por mês> e os limites dos alertas.

**Política do orçamento (escrita antes, como a régua do Método Enxuto):**
- VERDE (gastou menos de 50%): segue lançando.
- AMARELO (50% a 100%): lança só com o interruptor e a reversão prontos.
- VERMELHO (estourou): congela novidade neste serviço até o Thomas consertar a causa; pós-incidente sem culpa.
- Exceção: conserto de segurança e de lei não espera o orçamento.

**Revisão:** 15 minutos no dia 1 de cada mês: o gasto, o maior incidente, se a meta continua certa (meta que nunca é tocada está alta demais para o que o cliente sente; meta que estoura todo mês, ou o serviço ou a meta precisa mudar).
