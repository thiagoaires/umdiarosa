# Site do Elas Merecem um Dia Rosa — design

29/11/2026. Status: aprovado e publicado no endereço provisório.

## Intenção

Dar ao projeto um endereço próprio que passe credibilidade e transparência, e que transforme visitas em apoio: doação por PIX, doação de produtos, voluntariado e parceria de empresas. O público do site são os apoiadores (pessoas, empresas e instituições), não as mulheres atendidas.

O conteúdo segue o Word da idealizadora ("Site - EMDR.docx"). A conversa dela com o ChatGPT serve de referência para o que vem depois.

## Objetivos

- Explicar em poucos segundos o que é o projeto e levar ao "Quero apoiar".
- Deixar a doação por PIX a um toque: chave visível e botão de copiar.
- Receber cadastros de voluntários e de empresas parceiras no e-mail do projeto.
- Mostrar o que já foi feito (fotos) e o balanço do último mês.
- Abrir rápido em celular simples.

## Fora do escopo agora

Blog, agenda, números de impacto, página de documentos, página "quem faz acontecer", formulário de contato geral e termos de uso. Ficam para quando houver conteúdo.

## O que faria o site falhar mesmo funcionando

- Números, datas, nomes de parceiros ou depoimentos inventados.
- Foto de mulher atendida sem autorização de uso de imagem.
- Página pesada ou com texto difícil de ler no celular.
- Cara de outra marca (o estilo do Oura é base, não cópia).

## Restrições

- Estático, sem CMS e sem servidor. Hospedado no GitHub Pages, repositório público `thiagoaires/umdiarosa`.
- Sem domínio por enquanto: até registrar o `umdiarosa.com.br`, o site responde em `www.thiagoaires.com/umdiarosa/`. Por isso todos os caminhos são relativos.
- Quem atualiza é o Thiago, pelo Claude Code nesta pasta: a idealizadora manda o material (textos, fotos, balanço) e ele pede a atualização aqui.

## Abordagens

| Abordagem | Prós | Contras |
|---|---|---|
| Astro (gerador estático) | Cabeçalho e rodapé únicos, fotos otimizadas no build, fácil crescer para blog e agenda | Node e etapa de build para pouco conteúdo |
| **HTML e CSS puros, uma página (escolhida)** | Nada para instalar ou compilar; o arquivo é o site; o mais leve | Fotos precisam ser reduzidas antes de entrar; páginas extras repetem cabeçalho e rodapé |
| Next.js estático (como o site do Vitor) | Ferramenta conhecida | Pesado demais para o tamanho do site |

Escolha do Thiago: HTML puro. Haverá pouco conteúdo, e as atualizações passam pelo Claude Code a partir do material que a idealizadora envia. Então não faz falta um gerador de site, e o Claude cuida de reduzir as fotos a cada atualização.

## Como atualizar

Um `CLAUDE.md` na raiz do repositório guarda o roteiro para o Claude das próximas sessões: onde fica cada seção no `index.html`, como reduzir e nomear as fotos novas (`sips` do macOS, até 1600px de largura, JPEG), como trocar o balanço do mês mantendo o anterior na lista, como conferir o resultado no navegador e como publicar.

## Estrutura

Arquivos: `site/index.html` (a página), `site/privacidade.html`, `site/styles.css`, um `site/script.js` pequeno, fontes e imagens em `site/assets/`. O GitHub Actions publica só a pasta `site/`.

Menu fixo no topo, na ordem do Word: Início, Nossa História, O Projeto, Nossas Ações, Impacto e Prestação de Contas, Como Ajudar, Parceiros, Contato. No celular, o menu abre por um botão. O botão de destaque "Quero apoiar" leva à seção Como Ajudar, onde estão o PIX, o e-mail e o Instagram.

Seções da página, em ordem:

1. **Início.** Nome do projeto, as palavras Cuidar, Acolher, Conectar e Inspirar, e o texto do Word: "O Elas Merecem um Dia Rosa nasceu para proporcionar momentos de acolhimento, cuidado, autoestima e celebração para mulheres que enfrentam diferentes desafios em suas histórias." Botões "Quero apoiar" e "Conheça o projeto".
2. **Nossa História.** Texto e vídeos. Os vídeos ficam no YouTube e só carregam quando a pessoa toca no play, para não pesar a página.
3. **O Projeto.** Texto e uma foto.
4. **Nossas Ações.** Álbum com algumas fotos de ações realizadas e o aviso "uso de imagem autorizado". Toque na foto amplia.
5. **Impacto e Prestação de Contas.** A imagem do balanço do último mês, com descrição em texto para leitores de tela e opção de abrir em tamanho real. Os meses anteriores ficam listados como links.
6. **Como Ajudar.** Três caminhos:
   - **Doe:** "Sua contribuição ajuda a transformar uma ação em um momento de cuidado." Chave PIX `elasmerecemumdiarosa@gmail.com`, botão "Copiar PIX" com confirmação "Chave copiada" e, se der, QR code.
   - **Doe produtos:** alimentos, itens de higiene, cosméticos, kits de autocuidado, brindes, materiais para oficinas e itens para campanhas.
   - **Seja voluntário:** formulário com nome, e-mail, WhatsApp, área de interesse e "Como gostaria de ajudar?".
7. **Parceiros.** "Sua empresa pode fazer parte dessa rede de cuidado e solidariedade." Possibilidades: patrocínio de ações, doação de produtos, fornecimento de serviços, apoio institucional, voluntariado corporativo e parcerias para eventos. Formulário com nome da empresa, CNPJ, responsável, e-mail, telefone, tipo de parceria e mensagem, enviado pelo botão "Quero ser parceiro". Logos de quem já apoiou entram aqui quando existirem.
8. **Contato.** E-mail e Instagram (@elasmerecem_umdiarosa).

Rodapé: nome, as quatro palavras, Instagram, e-mail, link para a política de privacidade e "© 2026 Elas Merecem um Dia Rosa".

## Formulários

- Enviados pelo Web3Forms (gratuito, até 250 envios por mês) para `elasmerecemumdiarosa@gmail.com`. É preciso gerar uma chave de acesso no web3forms.com com esse e-mail.
- Proteção contra spam por campo invisível (honeypot), sem captcha.
- Após o envio, a página mostra a confirmação ali mesmo, sem sair do site. Se falhar, a mensagem diz o que aconteceu e oferece o e-mail como alternativa.
- Cada formulário avisa para que os dados servem e aponta para a política de privacidade.

## Privacidade

Página simples: quais dados os formulários coletam, para que, quem recebe (o projeto, via Web3Forms) e como pedir para apagar (por e-mail). O site não usa cookies nem estatísticas de visita, e as fontes são servidas pelo próprio site, então não há banner de cookies.

## Visual

Segue o `design-landing-page.md`: estrutura do Oura com as cores e fontes do projeto.

- **Cores:** fundo rosa-claro `#fdeef2` com manchas suaves em aquarela, magenta `#c2185b` só nos botões de ação, vinho `#7a1040` em títulos e textos, tons de rosa de apoio e um dourado discreto.
- **Fontes:** Fraunces fina nos títulos, Hanken Grotesk no texto, Parisienne (cursiva) em no máximo uma ou duas palavras por seção, nunca em botões ou informações.
- **Formas:** botões em pílula, cartões com cantos de 24px e corações em traço fino. O momento marcante é um coração que se desenha sozinho quando a página abre, sem movimento para quem desativou animações.
- **Qualidade mínima:** texto de 18px, botões de pelo menos 44px, contraste AA e foco visível no teclado.

## Publicação

Um workflow do GitHub Actions publica a pasta `site/` a cada envio para `main`. O site vai ao ar já no endereço provisório, para a idealizadora revisar no próprio celular. O domínio é configurado depois do registro no registro.br.

## Decisões do Claude (para revisar)

- Página inicial longa, com o menu levando a cada seção.
- "Quero apoiar" leva a Como Ajudar em vez de abrir direto o e-mail ou o Instagram.
- Contato sem formulário próprio, só e-mail e Instagram.
- Vídeos no YouTube com carregamento sob demanda.
- Balanço como imagem com descrição em texto, e meses anteriores como links.
- Textos que faltarem entram como rascunho a partir do Word e do Instagram, marcados para revisão. Seções sem foto mostram um espaço reservado discreto.

## Pendências

- Chave do Web3Forms.
- Textos de Nossa História e O Projeto, fotos, vídeos, logo e a imagem do balanço.
- Nome e cidade de quem recebe o PIX (aparecem para quem paga e são necessários para o QR code).
- Número de WhatsApp, se quiserem como contato.
