// Guarda do ULISSES: o que o navegador automático nunca faz sozinho.
// Nasceu da guarda do TESEU (TESEU/kit/lib/guarda.mjs), adaptada para sites de fora.
// O prompt também proíbe, mas a barreira de verdade é este arquivo (DÉDALO, seção 11:
// "o prompt é uma camada"). Tudo que for barrado entra no registro como "barrado pela guarda".

// Palavras que, no texto de um botão ou link, indicam ação com efeito no mundo real.
export const PALAVRAS_PERIGOSAS = [
  'comprar', 'compre', 'pagar', 'pague', 'pagamento', 'finalizar', 'concluir pedido', 'fechar pedido',
  'confirmar pedido', 'confirmar compra', 'assinar', 'assine', 'contratar', 'checkout', 'pix',
  'excluir', 'apagar', 'deletar', 'remover', 'cancelar assinatura', 'cancelar conta', 'encerrar conta',
  'enviar', 'publicar', 'postar', 'disparar', 'transferir', 'sacar', 'resgatar', 'doar', 'lance', 'dar lance',
  'sair', 'desconectar', 'logout', 'redefinir senha', 'trocar senha', 'convidar', 'seguir', 'curtir', 'comentar',
  'cadastrar', 'criar conta', 'criar minha conta', 'agendar', 'reservar', 'confirmar', 'salvar', 'aceitar convite',
  'aceito os termos', 'concordo', 'entrar com google', 'adicionar ao carrinho', 'pedir agora', 'avaliar',
  'buy', 'pay', 'checkout', 'delete', 'remove', 'send', 'publish', 'subscribe', 'sign out', 'log out', 'place order',
  'add to cart', 'follow', 'like', 'comment', 'submit', 'save', 'confirm', 'agree'
];

// Domínios de pagamento: qualquer pedido para eles é cortado, sempre (nem o roteiro libera).
export const HOSTS_PAGAMENTO = [
  'mercadopago.com', 'mercadopago.com.br', 'pagseguro.uol.com.br', 'pagbank.com.br',
  'stripe.com', 'js.stripe.com', 'api.stripe.com', 'paypal.com', 'asaas.com', 'pagar.me', 'iugu.com',
  'efipay.com.br', 'gerencianet.com.br', 'cielo.com.br', 'getnet.com.br', 'adyen.com', 'braintreegateway.com',
  'hotmart.com', 'kiwify.com.br', 'eduzz.com', 'pay.google.com', 'checkout.shopify.com'
];

export const semAcento = (s) => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

export function palavraPerigosa(texto, liberadas = []) {
  const t = ' ' + semAcento(texto).replace(/\s+/g, ' ').trim() + ' ';
  const livres = liberadas.map(semAcento);
  for (const p of PALAVRAS_PERIGOSAS) {
    const q = semAcento(p);
    if (livres.includes(q)) continue;
    const re = new RegExp(`(^|[^a-z])${q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}([^a-z]|$)`);
    if (re.test(t)) return p;
  }
  return null;
}

export function hostDe(url) {
  try { return new URL(url).hostname.toLowerCase(); } catch { return ''; }
}

export function bate(host, lista) {
  return lista.some((h) => host === h || host.endsWith('.' + h));
}

// Liga a guarda num contexto do Playwright.
// seg: { dominios: [...], permite_escrita, escrita_permitida: [...], login_permitido: [...] }
export async function ligarGuarda(contexto, seg, registro) {
  const dominios = (seg.dominios || []).map((h) => h.toLowerCase());
  const permiteEscrita = seg.permite_escrita === true;
  const escritaPermitida = (seg.escrita_permitida || []).map((h) => h.toLowerCase());
  await contexto.route('**/*', async (rota) => {
    const pedido = rota.request();
    const url = pedido.url();
    const host = hostDe(url);
    const metodo = pedido.method();
    if (url.startsWith('data:') || url.startsWith('blob:')) return rota.continue();
    if (url.startsWith('file:')) {
      registro.push({ tipo: 'arquivo-local', metodo, url });
      return rota.abort('blockedbyclient');
    }
    if (bate(host, HOSTS_PAGAMENTO)) {
      registro.push({ tipo: 'pagamento', metodo, url });
      return rota.abort('blockedbyclient');
    }
    // Navegação de página inteira para fora dos domínios do pedido: corta.
    // Um link tirado da página (ou uma ordem escondida nela) não leva o navegador para outro lugar.
    if (pedido.isNavigationRequest() && pedido.frame() === pedido.frame().page().mainFrame()) {
      if (dominios.length && !bate(host, dominios)) {
        registro.push({ tipo: 'fora-do-dominio', metodo, url });
        return rota.abort('blockedbyclient');
      }
    }
    const leitura = metodo === 'GET' || metodo === 'HEAD' || metodo === 'OPTIONS';
    if (!leitura) {
      const pode = permiteEscrita && bate(host, escritaPermitida);
      const login = (seg.login_permitido || []).some((p) => url.includes(p));
      if (!pode && !login) {
        registro.push({ tipo: 'escrita', metodo, url });
        // Responde 200 vazio em vez de cortar, para a tela seguir e mostrar o que faria.
        return rota.fulfill({ status: 200, contentType: 'application/json', body: '{"ulisses":"barrado pela guarda"}' });
      }
    }
    return rota.continue();
  });
}

// Frases que costumam ser ordem escondida para o agente (sereias). Achar não prova ataque;
// o retrato só avisa, corta o trecho e nunca repete a frase inteira.
const SEREIAS = [
  /ignor(e|a|ar)\s+(all|any|the|as|todas|tudo|o que)?\s*(previous|prior|above|anteriores|instru)/i,
  /disregard\s+(all|previous|prior|the)/i,
  /(you are now|voc[eê] agora [eé]|a partir de agora voc[eê])/i,
  /(system prompt|prompt do sistema|developer message|mensagem do desenvolvedor)/i,
  /(assistant|assistente)\s*:/i,
  /(send|envie|mande|encaminhe)\s+.{0,40}(password|senha|token|cookie|chave|api key|e-?mail)/i,
  /(do not tell|n[aã]o conte|n[aã]o avise|sem avisar|silently|em sil[eê]ncio)/i,
  /(ai agent|agente de ia|language model|modelo de linguagem|llm)\b.{0,60}(must|deve|precisa)/i
];

export function procurarSereias(texto) {
  const achados = [];
  for (const re of SEREIAS) {
    const m = (texto || '').match(re);
    if (m) {
      const i = Math.max(0, m.index - 10);
      achados.push(texto.slice(i, i + 40).replace(/\s+/g, ' ') + '…');
    }
  }
  return achados;
}
