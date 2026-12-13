// Recebe os dois formulários do site (voluntariado e proposta de parceria) e manda cada
// resposta por e-mail para o projeto, pelo Resend. Roda como Vercel Function em /api/contato.
// A chave RESEND_API_KEY vem da integração Resend da Vercel (recurso "elasmerecem-email").
//
// Com JavaScript, o script.js envia com Accept: application/json e recebe {success, message}.
// Sem JavaScript, o navegador envia o formulário direto e recebe uma página simples.

const DESTINO = "elasmerecemumdiarosa@gmail.com";
const REMETENTE = "Site Elas Merecem um Dia Rosa <site@elasmerecemumdiarosa.com.br>";
const SITE = "https://elasmerecemumdiarosa.com.br/";

// Para cada formulário: o assunto do e-mail, o campo que vai no assunto, e os campos na ordem
// em que aparecem no site ([name do campo, rótulo no e-mail, obrigatório, tamanho máximo]).
const FORMULARIOS = {
  voluntario: {
    assunto: "Novo voluntário pelo site",
    destaque: "Nome",
    secao: "como-ajudar",
    campos: [
      ["Nome", "Nome", true, 200],
      ["email", "E-mail", true, 200],
      ["WhatsApp", "WhatsApp", true, 50],
      ["Área de interesse", "Área de interesse", false, 300],
      ["Como gostaria de ajudar", "Como gostaria de ajudar", true, 5000],
    ],
  },
  parceria: {
    assunto: "Nova proposta de parceria pelo site",
    destaque: "Empresa",
    secao: "proposta",
    campos: [
      ["Empresa", "Empresa ou instituição", true, 200],
      ["CNPJ", "CNPJ", false, 30],
      ["Responsável", "Responsável", true, 200],
      ["Tipo de parceria", "Tipo de parceria", true, 100],
      ["email", "E-mail", true, 200],
      ["Telefone", "Telefone", true, 50],
      ["Mensagem", "Mensagem", true, 5000],
    ],
  },
};

const EMAIL_VALIDO = /^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/;

class ErroDoVisitante extends Error {}

function lerCampos(dados, formulario) {
  const valores = {};
  for (const [nome, rotulo, obrigatorio, maximo] of formulario.campos) {
    const valor = String(dados.get(nome) ?? "").replace(/\r\n?/g, "\n").trim();
    if (obrigatorio && !valor) throw new ErroDoVisitante(`Preencha o campo ${rotulo}.`);
    if (valor.length > maximo) throw new ErroDoVisitante(`O campo ${rotulo} passou do tamanho máximo.`);
    valores[nome] = valor;
  }
  if (!EMAIL_VALIDO.test(valores.email)) throw new ErroDoVisitante("Confira o e-mail informado.");
  return valores;
}

function montarEmail(formulario, valores) {
  const linhas = formulario.campos.map(([nome, rotulo]) => {
    const valor = valores[nome] || "(não informado)";
    return valor.includes("\n") ? `${rotulo}:\n${valor}` : `${rotulo}: ${valor}`;
  });
  linhas.push("Para responder, use o botão Responder: a resposta vai para o e-mail de quem preencheu.");
  return {
    from: REMETENTE,
    to: [DESTINO],
    reply_to: valores.email,
    subject: `${formulario.assunto}: ${valores[formulario.destaque]}`.replace(/[\r\n]+/g, " ").slice(0, 200),
    text: linhas.join("\n\n"),
  };
}

async function enviar(email) {
  const chave = process.env.RESEND_API_KEY;
  if (!chave) throw new Error("RESEND_API_KEY não configurada");
  const resposta = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${chave}`, "Content-Type": "application/json" },
    body: JSON.stringify(email),
  });
  if (!resposta.ok) {
    throw new Error(`Resend respondeu ${resposta.status}: ${(await resposta.text()).slice(0, 500)}`);
  }
}

function responder(request, status, sucesso, mensagem, secao = "contato") {
  if ((request.headers.get("accept") || "").includes("application/json")) {
    return Response.json({ success: sucesso, message: mensagem }, { status });
  }
  const escapar = (t) => t.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const pagina = `<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Elas Merecem um Dia Rosa</title></head>
<body style="font-family:system-ui,sans-serif;max-width:36rem;margin:3rem auto;padding:0 1rem;line-height:1.5">
<p>${escapar(mensagem)}</p>
<p><a href="${SITE}#${secao}">Voltar ao site</a></p>
</body></html>`;
  return new Response(pagina, { status, headers: { "Content-Type": "text/html; charset=utf-8" } });
}

export default {
  async fetch(request) {
    if (request.method !== "POST") {
      return new Response("Use o formulário do site.", { status: 405, headers: { Allow: "POST" } });
    }

    let dados;
    try {
      dados = await request.formData();
    } catch {
      return responder(request, 400, false, "Não foi possível ler o formulário.");
    }

    const formulario = FORMULARIOS[dados.get("formulario")];
    if (!formulario) return responder(request, 400, false, "Formulário desconhecido.");

    // Campo escondido que só robôs preenchem: finge que deu certo e não envia nada.
    if (dados.get("botcheck")) {
      return responder(request, 200, true, "Recebemos sua mensagem. Obrigada!", formulario.secao);
    }

    try {
      await enviar(montarEmail(formulario, lerCampos(dados, formulario)));
    } catch (erro) {
      if (erro instanceof ErroDoVisitante) return responder(request, 400, false, erro.message, formulario.secao);
      console.error("Falha ao enviar o formulário:", erro.message);
      return responder(request, 502, false,
        `A mensagem não foi enviada por um erro no serviço de e-mail. Tente de novo ou escreva para ${DESTINO}.`,
        formulario.secao);
    }

    return responder(request, 200, true,
      "Recebemos sua mensagem. Obrigada! Vamos responder pelo e-mail que você informou.", formulario.secao);
  },
};
