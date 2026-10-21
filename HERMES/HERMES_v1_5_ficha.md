# HERMES v1.5: ficha, manifesto e pontos em aberto

Ficha do `HERMES_v1_5.md`, feita pelo DÉDALO em 21/10/2026. Não faz parte do prompt. A ficha completa da versão anterior (`HERMES_v1_4_ficha.md`) continua valendo para tudo o que não está aqui: missão, público, contratos, modelo de ameaça e histórico.

## 1. Manifesto

| Campo | Valor |
| :---- | :---- |
| Arquivo | `HERMES_v1_5.md` |
| Tamanho | 111,239 caracteres; 790 linhas (texto com LF) |
| SHA-256 | `1c9cbb28b5e4fb7792d7e6aaaddcbc45c3ebb34f5a3d0f76919c6dbb4a93418f` |
| Versão anterior | `HERMES_v1_4.md` (88,047 caracteres; SHA-256 `a6010c2745995aa9095299348126289c0a1807e7d81b18bfd1baf6b0d2ed1a4a`) |
| Versões de fora juntadas | `recebidos_2026-10-21/HERMES_v1_2.md` (outra IA) e `recebidos_2026-10-21/HERMES_v1_3.md` (seção do Zelo) |
| Base de conhecimento | `HERMES_v1_4_base_conhecimento.md` (sem mudança) |
| Bateria | `HERMES_v1_4_bateria.md` mais os casos 25 a 31 de `recebidos_2026-10-21/HERMES_v1_2_bateria.md`; a seção 25 (Zelo) ainda não tem caso |
| Data | 21/10/2026 |
| Estado | **Junção conferida por script (nenhuma linha das duas versões perdida, fora o cabeçalho e as linhas que a outra versão reescreveu de propósito); não validada em plataforma.** |

## 2. O que mudou

- Da v1.2 feita em outra IA (20/10/2026): metáfora visual específica por conceito, leitura rápida no celular, brief e revisão da compreensão (seções 7, 10.1, 10.2, 10.5, 10.6, 10.9, 16 e 17); exemplos do Zelo delimitados, sem presumir funcionalidade.
- Da v1.3 de outra sessão do Claude (21/10/2026): seção 25 nova, dedicada ao Zelo (Espelho, Nome, Alívio, Convite; orçamento sem faturamento; marketing fora da Meta até R$ 200 por ação; conselhos profissionais; tamanho dos públicos), perfil do Zelo na seção 3 e ponteiro na 10.9. A regra final passa a ser a seção 26.
- Tudo da v1.4 (revisão geral da família) continua.

## 3. Como foi feita

Junção em três vias (`git merge-file`) a partir do ancestral comum, com os conflitos resolvidos à mão: cabeçalho (fica o título da v1.5) e lista de arquivos da seção 24 (fica a da v1.4 com a linha de `recebidos_2026-10-21/`). As duas notas de calibragem de fora foram mantidas com o rótulo "de fora". A conferência de perda comparou cada linha das duas versões com o resultado.

## 4. Pontos em aberto

- Rodar a bateria com os casos novos que vieram da versão de fora (estado: não executado).
- Os pontos em aberto da ficha anterior continuam como estavam.
