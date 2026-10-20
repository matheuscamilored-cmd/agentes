// Guarda do TESEU: o que o navegador automático nunca faz sozinho.
// O prompt também proíbe, mas a barreira de verdade é este arquivo (DÉDALO, seção 11:
// "o prompt é uma camada"). Tudo que for barrado entra no relatório como "barrado pela guarda".

// Palavras que, no texto de um botão ou link, indicam ação com efeito no mundo real.
export const PALAVRAS_PERIGOSAS = [
  'comprar', 'compre', 'pagar', 'pague', 'pagamento', 'finalizar', 'concluir pedido', 'fechar pedido',
  'confirmar pedido', 'confirmar compra', 'assinar', 'assine', 'contratar', 'checkout', 'pix',
  'excluir', 'apagar', 'deletar', 'remover', 'cancelar assinatura', 'cancelar conta', 'encerrar conta',
  'enviar', 'publicar', 'postar', 'disparar', 'transferir', 'sacar', 'resgatar', 'doar',
  'sair', 'desconectar', 'logout', 'redefinir senha', 'trocar senha', 'convidar',
  'cadastrar', 'criar conta', 'criar minha conta', 'agendar', 'reservar', 'confirmar', 'salvar', 'aceitar convite', 'entrar com google',
  'buy', 'pay', 'checkout', 'delete', 'remove', 'send', 'publish', 'subscribe', 'sign out', 'log out'
];

// Domínios de pagamento: qualquer pedido para eles é cortado, sempre.
export const HOSTS_PAGAMENTO = [
  'mercadopago.com', 'mercadopago.com.br', 'mercadolivre.com', 'pagseguro.uol.com.br', 'pagbank.com.br',
  'stripe.com', 'js.stripe.com', 'api.stripe.com', 'paypal.com', 'asaas.com', 'pagar.me', 'iugu.com',
  'efipay.com.br', 'gerencianet.com.br', 'cielo.com.br', 'getnet.com.br', 'adyen.com', 'braintreegateway.com',
  'hotmart.com', 'kiwify.com.br', 'eduzz.com', 'pay.google.com', 'apple.com/apple-pay'
];

const semAcento = (s) => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

export function palavraPerigosa(texto, liberadas = []) {
  const t = ' ' + semAcento(texto).replace(/\s+/g, ' ').trim() + ' ';
  const livres = liberadas.map(semAcento);
  for (const p of PALAVRAS_PERIGOSAS) {
    const q = semAcento(p);
    if (livres.includes(q)) continue;
    // palavra inteira, para "enviar" não pegar "reenviar código"? Pega sim, de propósito: reenviar também manda e-mail.
    const re = new RegExp(`(^|[^a-z])${q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`);
    if (re.test(t)) return p;
  }
  return null;
}

function hostDe(url) {
  try { return new URL(url).hostname.toLowerCase(); } catch { return ''; }
}

function bate(host, lista) {
  return lista.some((h) => host === h || host.endsWith('.' + h));
}

// Liga a guarda num contexto do Playwright. `seg` vem do roteiro (campo "seguranca").
export async function ligarGuarda(contexto, seg, registro) {
  const permiteEscrita = seg.permite_escrita === true;
  const escritaPermitida = (seg.escrita_permitida || []).map((h) => h.toLowerCase());
  await contexto.route('**/*', async (rota) => {
    const pedido = rota.request();
    const url = pedido.url();
    const host = hostDe(url);
    const metodo = pedido.method();
    if (url.startsWith('data:') || url.startsWith('blob:') || url.startsWith('file:')) return rota.continue();
    if (bate(host, HOSTS_PAGAMENTO)) {
      registro.push({ tipo: 'pagamento', metodo, url });
      return rota.abort('blockedbyclient');
    }
    const leitura = metodo === 'GET' || metodo === 'HEAD' || metodo === 'OPTIONS';
    if (!leitura) {
      const pode = permiteEscrita && bate(host, escritaPermitida);
      // Login com conta de teste: o roteiro diz quais endereços de login podem receber POST.
      const login = (seg.login_permitido || []).some((p) => url.includes(p));
      if (!pode && !login) {
        registro.push({ tipo: 'escrita', metodo, url });
        // Responde 200 vazio em vez de cortar, para a tela seguir e mostrar o que faria.
        return rota.fulfill({ status: 200, contentType: 'application/json', body: '{"teseu":"bloqueado pela guarda"}' });
      }
    }
    return rota.continue();
  });
}
