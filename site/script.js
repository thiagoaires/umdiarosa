// Elas Merecem um Dia Rosa: menu do celular, cópia do PIX e envio dos formulários.
// Sem JavaScript o site continua funcionando: o menu aparece como lista e os
// formulários são enviados direto para o Web3Forms.

const CHAVE_PLACEHOLDER = "COLOQUE_A_CHAVE_DO_WEB3FORMS";
const EMAIL = "elasmerecemumdiarosa@gmail.com";

function iniciarMenu() {
  const botao = document.querySelector(".topo__menu-botao");
  const menu = document.getElementById("menu");
  if (!botao || !menu) return;

  const definir = (aberto) => {
    botao.setAttribute("aria-expanded", String(aberto));
    botao.textContent = aberto ? "Fechar" : "Menu";
    menu.classList.toggle("menu--aberto", aberto);
  };

  botao.addEventListener("click", () => {
    definir(botao.getAttribute("aria-expanded") !== "true");
  });
  menu.addEventListener("click", (evento) => {
    if (evento.target.closest("a")) definir(false);
  });
  document.addEventListener("keydown", (evento) => {
    if (evento.key === "Escape" && botao.getAttribute("aria-expanded") === "true") {
      definir(false);
      botao.focus();
    }
  });
}

function iniciarCopiarPix() {
  document.querySelectorAll("[data-copiar]").forEach((botao) => {
    const chave = document.getElementById(botao.dataset.copiar);
    const aviso = document.getElementById(botao.dataset.aviso);
    if (!chave || !aviso) return;

    botao.addEventListener("click", async () => {
      const texto = chave.textContent.trim();
      try {
        await navigator.clipboard.writeText(texto);
        aviso.textContent = "Chave copiada. Agora é só colar no app do seu banco.";
      } catch {
        window.getSelection().selectAllChildren(chave);
        aviso.textContent = "Não deu para copiar sozinho. A chave ficou selecionada: copie e cole no app do seu banco.";
      }
    });
  });
}

function mostrarAviso(elemento, tipo, mensagem) {
  elemento.dataset.tipo = tipo;
  elemento.textContent = mensagem;
}

function iniciarFormularios() {
  document.querySelectorAll("form[data-formulario]").forEach((form) => {
    const aviso = form.querySelector(".form__aviso");
    const botao = form.querySelector('button[type="submit"]');

    form.addEventListener("submit", async (evento) => {
      evento.preventDefault();

      if (form.elements.access_key.value === CHAVE_PLACEHOLDER) {
        mostrarAviso(aviso, "erro", `O formulário ainda não está ativo. Escreva para ${EMAIL}.`);
        return;
      }

      const textoDoBotao = botao.textContent;
      botao.disabled = true;
      botao.textContent = "Enviando…";
      aviso.textContent = "";

      try {
        const resposta = await fetch(form.action, {
          method: "POST",
          headers: { Accept: "application/json" },
          body: new FormData(form),
        });
        const dados = await resposta.json().catch(() => ({}));
        if (!resposta.ok || !dados.success) throw new Error("servico");
        form.reset();
        mostrarAviso(aviso, "ok", "Recebemos sua mensagem. Obrigada! Vamos responder pelo e-mail que você informou.");
      } catch (erro) {
        const motivo = erro instanceof TypeError
          ? "A mensagem não foi enviada porque a conexão com a internet falhou."
          : "A mensagem não foi enviada por um erro no serviço de formulários.";
        mostrarAviso(aviso, "erro", `${motivo} Tente de novo ou escreva para ${EMAIL}.`);
      } finally {
        botao.disabled = false;
        botao.textContent = textoDoBotao;
      }
    });
  });
}

iniciarMenu();
iniciarCopiarPix();
iniciarFormularios();
