# MIDAS · Revisão geral da família de 20/10/2026 · E. Números do LifeFit no código (ficha v1.0, ponto 9)

**Pergunta do DÉDALO:** o núcleo do MIDAS (seção 3) e a base (M5) dizem que o LifeFit tem "mensalidade de referência R$ 49,90, taxa do meio de pagamento 4,99% e imposto de 6%, segundo o hub financeiro de 2026-10; conferir". O preço e a taxa batem com o código do app?

**Onde olhei (só leitura, 20/10/2026):** `/home/user/Lifefit`, LifeFit v0.22.0 (`src/lib/version.ts`, `APP_VERSION = "0.22.0"`; última migration `20261019002100_fotos_das_etapas.sql`), mais `/home/user/Zelo` e `/home/user/mobpad` para comparação.

**O que procurei:** `49,90`, `49.90`, `4,99`, `4.99`, `stripe`, `mercadopago`, `mercado pago`, `pagar.me`, `asaas`, `checkout`, `mensalidade`, `assinatura`, `billing`, `subscription`, `price`, `pagamento`, em `src/`, `supabase/` (migrations e testes) e `package.json`; o `CLAUDE.md` do projeto inteiro; o histórico do git (`git log`) por "preço", "pagamento", "assinatura".

**Resultado:**

| Item | Achado |
| :---- | :---- |
| Preço R$ 49,90 | Não existe no código, no banco (migrations) nem no `CLAUDE.md`. As 39 linhas que a busca devolveu são todas `push_subscriptions` / `PushSubscription` (notificações Web Push), nada de assinatura paga |
| Taxa 4,99% | Não existe. Não há integração com meio de pagamento: as dependências são `@supabase/ssr`, `@supabase/supabase-js`, `lucide-react`, `maplibre-gl`, `next`, `react`, `react-dom`, `server-only`, `web-push`, `zod`. Nada de Stripe, Mercado Pago, Pagar.me, Asaas ou PagBank |
| Imposto 6% | Não existe (o app não calcula imposto) |
| "Plano" | As ocorrências são `meal_plans` (plano alimentar) e o texto do assistente "Plano: pago/grátis" para o Gemini (a IA que lê foto e conversa), não uma assinatura do paciente |
| Zelo e mobpad | O Zelo não tem preço gravado no código (teste grátis de 14 dias e planos Básico e Pro aparecem só como nomes); o mobpad tem "49,90" só como texto de exemplo numa mensagem de erro, sem relação com o LifeFit |

**Conclusão:** os três números não vêm do software; vêm só do "hub financeiro" do Matheus (planilha ou painel fora do repositório). Não dá para confirmar nem corrigir pelo código. O núcleo continua com os números como referência "a conferir com o Matheus" e ganha uma frase dizendo que o app não tem meio de pagamento nem preço gravado (para o MIDAS não supor que existe checkout pronto). Coincidência registrada (D4): 4,99% é a taxa de crédito à vista do plano base do PagBank nas tabelas de terceiros de 2026; pode ser a origem do número, mas isso é suposição.

**Pedido que sai disto (relatório, "Só o Matheus decide"):** confirmar os três números na primeira conversa real do MIDAS sobre o LifeFit e, se houver meio de pagamento escolhido, dizer qual, para a taxa entrar na base com fonte.

**Pedido ao Thomas (relatório, "Pedidos aos outros agentes"):** quando o LifeFit ganhar cobrança, o preço e a taxa do meio de pagamento devem ficar em um lugar só (configuração do administrador ou tabela), com data, para o MIDAS e a Central dos Agentes lerem.
