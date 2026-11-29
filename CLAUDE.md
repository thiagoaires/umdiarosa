# Site do Elas Merecem um Dia Rosa

Site estático do projeto social Elas Merecem um Dia Rosa. A idealizadora manda o material (textos, fotos, balanços) e o Thiago pede a atualização ao Claude nesta pasta. Não há CMS.

- Repositório: `thiagoaires/umdiarosa` (público). Cada push em `main` publica pelo GitHub Actions (`.github/workflows/pages.yml`).
- Endereço provisório: https://www.thiagoaires.com/umdiarosa/ — o domínio `umdiarosa.com.br` ainda não foi registrado.
- Desenho aprovado: `docs/superpowers/specs/2026-11-29-site-design.md`. Direção visual: `design-landing-page.md`.

## Regras

- Nunca inventar números, datas, nomes de parceiros, depoimentos ou histórias. Texto que não veio da idealizadora entra como rascunho, marcado com `<!-- RASCUNHO: revisar -->`.
- Foto de mulher atendida só com autorização de uso de imagem. Na dúvida, perguntar ao Thiago antes de publicar.
- Caminhos sempre relativos (`assets/...`, nunca `/assets/...`): o site roda numa subpasta até o domínio existir.
- A cursiva (Parisienne) aparece só nas quatro palavras do Início e no rodapé. Botões, contatos e instruções ficam na fonte simples.
- Antes de cada commit: `python3 scripts/checar_site.py` precisa terminar em `OK`. O aviso da chave do Web3Forms é esperado enquanto ela não existir.

## Arquivos

- `site/index.html` — a página inteira. Seções em ordem: `#inicio`, `#nossa-historia`, `#o-projeto`, `#nossas-acoes`, `#prestacao-de-contas`, `#como-ajudar`, `#parceiros`, `#contato`.
- `site/privacidade.html` — política de privacidade.
- `site/styles.css` — todos os estilos; cores e medidas em `:root`.
- `site/script.js` — menu do celular, botão "Copiar PIX" e envio dos formulários.
- `site/assets/` — fontes, aquarela, coração, imagem de compartilhamento (`og.jpg`) e, quando houver, `fotos/`, `balancos/`, `parceiros/`.
- `scripts/checar_site.py` — verificador; `scripts/og.html` — gera `og.jpg` (servir a raiz do repositório e capturar em 1200×630).

## Como atualizar

**Ver no navegador antes de publicar:** `cd site && python3 -m http.server 8765` e abrir http://127.0.0.1:8765. Conferir em 390px e 1280px de largura, sem rolagem lateral.

**Textos:** editar a seção pelo id em `site/index.html`. Ao trocar um rascunho pelo texto da idealizadora, apagar o comentário `RASCUNHO`.

**Fotos (qualquer seção):** reduzir antes de colocar no site. Nomes em minúsculas, sem acento, com hífens.

```sh
sips -Z 1600 -s format jpeg -s formatOptions 80 ORIGINAL --out site/assets/fotos/NOME.jpg     # tamanho grande
sips -Z 800  -s format jpeg -s formatOptions 78 ORIGINAL --out site/assets/fotos/NOME-p.jpg   # miniatura do álbum
sips -g pixelWidth -g pixelHeight site/assets/fotos/NOME-p.jpg                                  # para width/height
```

Toda `<img>` leva `alt` descrevendo a cena, `width` e `height` reais e `loading="lazy"` (menos a primeira da página).

- **O projeto:** trocar o bloco `.foto-reservada` pelo `<img class="foto">` indicado no comentário FOTO.
- **Nossas ações:** usar a estrutura do comentário ÁLBUM (`<ul class="album">`, miniatura com link para a foto grande) e manter a linha "Uso de imagem autorizado." O parágrafo e o botão do Instagram podem continuar.

**Balanço do mês:** salvar como `site/assets/balancos/AAAA-MM.jpg` (`sips -Z 1600 ...`). Usar a estrutura do comentário BALANÇO: a imagem do mês mais recente em destaque, com `alt` transcrevendo os números principais (o que entrou e como foi usado), e o mês anterior passando para a lista "Meses anteriores".

**Vídeos (Nossa história):** subir no YouTube, como não listado se preferirem. Antes do primeiro vídeo, criar no `script.js` uma fachada (miniatura com botão de play que só troca por `<iframe>` de `youtube-nocookie.com` ao tocar) e acrescentar o YouTube na seção "O que o site não faz" da política de privacidade.

**Logos de parceiros:** em `site/assets/parceiros/`, listados no ponto marcado LOGOS da seção `#parceiros`, cada um com `alt` igual ao nome da empresa.

**Chave do Web3Forms:** quando chegar, trocar `COLOQUE_A_CHAVE_DO_WEB3FORMS` pela chave nos dois formulários de `site/index.html`, publicar e fazer um envio de teste de cada formulário no site publicado.

**Publicar:**

```sh
python3 scripts/checar_site.py && git add -A && git commit -m "..." && git push
gh run watch --repo thiagoaires/umdiarosa   # acompanhar até terminar
```

## Quando o domínio umdiarosa.com.br for registrado

1. No registro.br, apontar o DNS para o GitHub Pages: registros A `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; AAAA `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`; CNAME `www` → `thiagoaires.github.io`.
2. Verificar o domínio na conta do GitHub (Settings → Pages → verified domains) para ninguém mais usá-lo.
3. `gh api -X PUT repos/thiagoaires/umdiarosa/pages -f cname=umdiarosa.com.br`, esperar o certificado e ligar `https_enforced`.
4. No site: apagar `<meta name="robots" content="noindex">` das duas páginas, trocar `og:url` e `og:image` para `https://umdiarosa.com.br/...` e acrescentar `<link rel="canonical" href="https://umdiarosa.com.br/">`.

## Pendências (conferir antes de dizer que algo está pronto)

- Chave do Web3Forms (cadastro em web3forms.com com o Gmail do projeto).
- Textos de Nossa História e O Projeto (hoje rascunhos), fotos, vídeos, logo e a primeira imagem de balanço.
- Nome e cidade de quem recebe o PIX: aparecem para quem paga e permitem gerar o QR code do PIX.
- WhatsApp de contato, se quiserem.
- Revisão da política de privacidade pela idealizadora.
