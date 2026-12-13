// Elas Merecem um Dia Rosa: menu do celular, cópia do PIX e envio dos formulários.
// Sem JavaScript o site continua funcionando: o menu aparece como lista e os
// formulários são enviados direto para api/contato, que manda o e-mail (ver api/contato.js).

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
        anunciar(aviso, "Chave copiada. Agora é só colar no app do seu banco.");
      } catch (erro) {
        window.getSelection().selectAllChildren(chave);
        anunciar(aviso, "Não deu para copiar sozinho. A chave ficou selecionada: copie e cole no app do seu banco.");
      }
    });
  });
}

// Esvazia e preenche de novo, para o leitor de tela anunciar mesmo uma mensagem repetida.
function anunciar(elemento, mensagem, tipo = "") {
  elemento.textContent = "";
  elemento.dataset.tipo = tipo;
  setTimeout(() => { elemento.textContent = mensagem; }, 100);
}

function iniciarFormularios() {
  document.querySelectorAll("form[data-formulario]").forEach((form) => {
    const aviso = form.querySelector(".form__aviso");
    const botao = form.querySelector('button[type="submit"]');

    form.addEventListener("submit", async (evento) => {
      evento.preventDefault();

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
        // 400: faltou ou sobrou algo no que a pessoa preencheu; a mensagem do servidor diz o quê.
        if (resposta.status === 400 && dados.message) {
          anunciar(aviso, dados.message, "erro");
          return;
        }
        if (!resposta.ok || !dados.success) throw new Error("servico");
        form.reset();
        anunciar(aviso, "Recebemos sua mensagem. Obrigada! Vamos responder pelo e-mail que você informou.", "ok");
      } catch (erro) {
        const motivo = erro instanceof TypeError
          ? "A mensagem não foi enviada porque a conexão com a internet falhou."
          : "A mensagem não foi enviada por um erro no serviço de e-mail.";
        anunciar(aviso, `${motivo} Tente de novo ou escreva para ${EMAIL}.`, "erro");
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
