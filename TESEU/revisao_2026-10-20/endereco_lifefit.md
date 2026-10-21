# TESEU · revisão de 2026-10-20 · o endereço do LifeFit (ponto 1 da ficha v1.0)

**Problema:** na v1.0, `lifefit.vercel.app` respondeu 404 NOT_FOUND da Vercel em toda página, na nuvem do GitHub e no computador do Matheus; 12 jornadas "passaram" na tela de erro até o kit ganhar a regra de S1 em 404.

**O que foi feito em 2026-10-20:**

1. `curl` e WebFetch em `https://lifefit.vercel.app/` e `/entrar`: o proxy do contêiner recusou o CONNECT (403) e o WebFetch deu ENOTFOUND. Não deu para ver o site de verdade daqui. [NÃO CONFIRMADO]
2. `gh api repos/matheuscamilored-cmd/Lifefit`: campo `homepage` = `https://lifefit-rho.vercel.app`; repositório privado; último push 2026-10-19. [OFICIAL para o registro]
3. `https://lifefit-rho.vercel.app/`: também não abriu daqui (proxy). [NÃO CONFIRMADO]
4. Repositório do LifeFit: sem `vercel.json`; `lifefit.vercel.app` só em `src/lib/env.test.ts`, como exemplo; `src/lib/env.ts` monta o endereço por `NEXT_PUBLIC_SITE_URL` e `VERCEL_PROJECT_PRODUCTION_URL`. O endereço publicado não está no código.
5. Os outros repositórios seguem o mesmo padrão de sufixo da Vercel: `erp-service-tau`, `zelo-red`. A Vercel acrescenta um sufixo quando o nome simples já está tomado por outro projeto.

**Conclusão (hipótese, confiança média):** `lifefit.vercel.app` nunca foi do projeto; o 404 NOT_FOUND é a resposta da Vercel para um subdomínio sem deploy ligado. O endereço do registro é `lifefit-rho.vercel.app`. A página da Vercel sobre o erro não abriu para confirmar o significado exato.

**O que fica para o Matheus:** confirmar o endereço. Aí a mudança é uma linha no `lifefit.json` (`"base": "https://lifefit-rho.vercel.app"`) e uma rodada na nuvem do GitHub; o roteiro foi mantido como está de propósito até a confirmação (prompt, seção 11).

**Regra que nasceu daí (prompt v1.1):** conferir o endereço publicado no registro do repositório antes de cada rodada (seções 6 e 7, checklist 14) e tratar 404 em toda página, com endereço divergente do registro, como "endereço errado" (8.6), não como S1 (caso 27 da bateria).
