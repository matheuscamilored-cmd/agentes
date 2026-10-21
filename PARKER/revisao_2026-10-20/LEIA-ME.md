# Pasta `revisao_2026-10-20/` do PARKER

Notas e scripts da revisão geral da família de 20/10/2026 (pedida pelo Matheus, coordenada pelo DÉDALO v1.9), que levou o PARKER da v1.0 à v1.1. Nada aqui faz parte do prompt. A pasta `pesquisa_2026-10-20/` ao lado é da criação da v1.0, no mesmo dia, e não foi alterada.

| Arquivo | O que é |
| :---- | :---- |
| `fatos_conferidos.md` | Cada fato conferido na revisão, com a busca feita, o que a busca citou, os endereços devolvidos, a data (2026-10-20) e o rótulo de força; a lista do que não consegui abrir (nenhuma página abriu nesta rodada) e as 36 buscas na ordem |
| `contas_19_1.py` e `contas_19_1.md` | Script e saída da conferência das contas do exemplo 19.1 (modelo da seção 10.2); a leitura do resultado |
| `conferencia_perda.py` e `conferencia_perda.md` | Script do brief e a saída para núcleo, base e bateria; as 17 linhas reescritas de propósito, com o motivo |
| `remissoes_parker.py` e `remissoes.md` | Script e resultado da conferência de cada "seção N" citada no prompt (74 remissões, nenhuma quebrada) |
| `mudancas_nucleo_v1_1.py`, `mudancas_base_v1_1.py`, `mudancas_bateria_v1_1.py` | Os scripts que geraram os três arquivos v1.1 a partir dos v1.0 por substituições exatas (cada trecho antigo precisa ocorrer uma única vez; o script para com erro se não ocorrer). Servem para reproduzir ou auditar a mudança: `python3 -I mudancas_nucleo_v1_1.py ../PARKER_v1_0.md /tmp/saida.md` e comparar com `../PARKER_v1_1.md` (a bateria teve dois ajustes à mão depois do script, descritos em `conferencia_perda.md`) |

Rode todos os scripts com `python3 -I` e a partir de outra pasta, passando os caminhos como argumentos; nenhum deles lê a web.
