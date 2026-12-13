# Site do Elas Merecem um Dia Rosa

Site estático do projeto social Elas Merecem um Dia Rosa. A idealizadora manda o material (textos, fotos, balanços) e o Thiago pede a atualização ao Claude nesta pasta. Não há CMS.

- Repositório: `thiagoaires/umdiarosa` (público). Cada push em `main` publica pelo GitHub Actions (`.github/workflows/pages.yml`).
- Endereço: https://elasmerecemumdiarosa.com.br/ (ver "Domínio"). O endereço provisório antigo, https://www.thiagoaires.com/umdiarosa/, redireciona para ele.
- Desenho aprovado: `docs/superpowers/specs/2026-11-29-site-design.md`. Direção visual: `design-landing-page.md`.

## Situação em 29/11/2026: versão final no ar (domínio próprio desde 13/12/2026)

Visual "A com as seções da B", escolhido pelo Thiago no visual companion (maquetes em `.superpowers/brainstorm/`). Todo o CSS fica em `site/styles.css`, usado pelas duas páginas. Seções da página inicial: `#inicio`, Ela cuida de tantos universos, `#nossa-historia` (relato tirado dos vídeos), `#por-que-nasceu` (vídeos), `#o-projeto`, `#nossas-acoes` (inclui o próximo evento, "Elas Merecem Celebrar"), `#prestacao-de-contas`, `#como-ajudar` (PIX, Doe produtos, formulário de voluntário), `#parceiros` (convite e formulário `#proposta`) e `#contato` (rodapé). O menu do celular abre pelo botão "Menu" (`script.js`).

Respostas da idealizadora (29/11/2026):
- **Fotos:** nenhuma pessoa além da Tainara e da Carol tem autorização de uso de imagem. Todo rosto de participante ou de terceiro (inclusive funcionários de empresas parceiras) é borrado antes de publicar. Ela vai começar a colher o termo de autorização no próximo encontro e talvez consiga algumas da ação anterior.
- **Vídeos:** os três vídeos longos (IMG_5276, IMG_5278, IMG_5280) são da Carol, da Tainara e da Leidy e entram em Nossa história, contando por que o projeto nasceu.
- **Lema:** três palavras: Cuidar, Conectar, Inspirar.

Como borrar rostos: `scripts/borrar_rostos.py` (comandos `marcar` e `borrar`, explicados no próprio arquivo). Por dentro, ele faz isto: detectar rostos com o Vision do macOS (Swift, `VNDetectFaceRectanglesRequest`) na foto inteira e em pedaços ampliados, conferir cada rosto numerado a olho, acrescentar à mão os que escaparem (perfil, rosto pequeno) e borrar com máscara elíptica (`-compose CopyOpacity`). Foto em que não dá para garantir todos os rostos fica de fora. Os arquivos borrados terminam em `-b.jpg`.

As fotos com rosto sem borrar ficaram públicas entre 15:55 e 16:43 de 29/11/2026. Em 29/11 o histórico foi reescrito (`git filter-branch`, com autorização do Thiago) e enviado à força, e os artefatos de publicação com essas fotos foram apagados. Os commits antigos (`bea6515`, `66770c3`, `b754a07`, `720d208`, `3279ea9`) ainda podem ser abertos pelo endereço exato até o suporte do GitHub limpá-los ou o repositório ser recriado.

Ainda falta: chave do Web3Forms (os formulários avisam que não estão ativos), confirmar com a idealizadora a lista de doações do "Elas Merecem Celebrar" (tirada da conversa dela com o ChatGPT) e o primeiro balanço do mês.

## Regras

- Nunca inventar números, datas, nomes de parceiros, depoimentos ou histórias. Texto que não veio da idealizadora entra como rascunho, marcado com `<!-- RASCUNHO: revisar -->`.
- Rosto de participante ou de terceiro só aparece com termo de autorização assinado; sem termo, borrar (ver Situação). Na dúvida, perguntar ao Thiago antes de publicar.
- Caminhos sempre relativos (`assets/...`, nunca `/assets/...`): o verificador recusa caminho absoluto, e assim o site funciona tanto no domínio quanto numa subpasta.
- O lema tem três palavras: Cuidar, Conectar, Inspirar. A cursiva (Parisienne) fica para palavras de destaque e nomes; botões, contatos e instruções ficam na fonte simples.
- Antes de cada commit: `git add -A` e depois `python3 scripts/checar_site.py` precisa terminar em `OK` (ele acusa arquivo de `site/` fora do git e foto com EXIF). O aviso da chave do Web3Forms é esperado enquanto ela não existir. Ao mexer nos scripts de `scripts/`, rodar também `python3 -m unittest discover -s tests`.
- O `.gitignore` global do Thiago ignora `*.js`; o `.gitignore` do projeto desfaz isso com `!*.js`. Não remover.

## Arquivos

- `site/index.html` — a página inteira. Seções em ordem: `#inicio`, `#nossa-historia`, `#o-projeto`, `#nossas-acoes`, `#prestacao-de-contas`, `#como-ajudar`, `#parceiros`, `#contato`.
- `site/privacidade.html` — política de privacidade.
- `site/styles.css` — todos os estilos; cores e medidas em `:root`.
- `site/script.js` — menu do celular, botão "Copiar PIX" e envio dos formulários.
- `site/assets/` — fontes, aquarela, coração, imagem de compartilhamento (`og.jpg`) e, quando houver, `fotos/`, `balancos/`, `parceiros/`.
- `scripts/checar_site.py` — verificador; `scripts/preparar_foto.py` — prepara fotos; `scripts/og.html` — gera `og.jpg` (servir a raiz do repositório, capturar em 1200×630 e passar pelo `preparar_foto.py`).
- `tests/` — testes das ferramentas (`python3 -m unittest discover -s tests`; usam o `sips`, então só rodam no Mac).

## Como atualizar

**Ver no navegador antes de publicar:** `cd site && python3 -m http.server 8765` e abrir http://127.0.0.1:8765. Conferir em 320, 360, 390, 430, 480, 768 e 1280px de largura: sem rolagem lateral e com o cabeçalho numa linha só.

**Textos:** editar a seção pelo id em `site/index.html`. Ao trocar um rascunho pelo texto da idealizadora, apagar o comentário `RASCUNHO`.

**Fotos (qualquer seção):** sempre pelo `preparar_foto.py`, nunca copiando o arquivo original nem usando o `sips` direto: foto de celular guarda a localização (GPS) de onde foi tirada, e o script apaga esses dados, gira a foto conforme o celular e reduz o tamanho. Nomes em minúsculas, sem acento, com hífens.

```sh
python3 scripts/preparar_foto.py ORIGINAL site/assets/fotos/NOME.jpg                  # tamanho grande (até 1600px)
python3 scripts/preparar_foto.py ORIGINAL site/assets/fotos/NOME-p.jpg --maximo 800   # miniatura do álbum
```

Cada comando imprime o `width` e o `height` para colar na `<img>`.

Toda `<img>` leva `alt` descrevendo a cena, `width` e `height` reais e `loading="lazy"` (menos a primeira da página).

- **O projeto:** trocar o bloco `.foto-reservada` pelo `<img class="foto">` indicado no comentário FOTO.
- **Nossas ações:** usar a estrutura do comentário ÁLBUM (`<ul class="album">`, miniatura com link para a foto grande) e manter a linha "Uso de imagem autorizado." O parágrafo e o botão do Instagram podem continuar.

**Balanço do mês:** salvar como `site/assets/balancos/AAAA-MM.jpg` com o `preparar_foto.py`. Usar a estrutura do comentário BALANÇO: a imagem do mês mais recente em destaque, com `alt` transcrevendo os números principais (o que entrou e como foi usado), e o mês anterior passando para a lista "Meses anteriores".

**Vídeos (seção `#por-que-nasceu`):** ficam no próprio site, em `site/assets/videos/`, com `preload="none"` e capa em `site/assets/fotos/video-NOME.jpg`. O vídeo de iPhone guarda a localização: converter sempre com `ffmpeg -i ORIGINAL.MOV -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 -vf scale=540:960 -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -ac 1 -movflags +faststart site/assets/videos/NOME.mp4` (o verificador recusa vídeo com localização). Hoje: Tainara Oliveira (IMG_5280), Carol Barbosa (IMG_5276) e Leidy Aquino (IMG_5278). Legendas em `NOME.vtt`, ligadas por `<track kind="captions" default>`: geradas com o whisper.cpp (`whisper-cli -m ~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin -f AUDIO.wav -l pt -ovtt -ml 48 -sow`, áudio em WAV 16 kHz mono) e revisadas à mão. O modelo costuma inventar um crédito de legenda no silêncio do fim: conferir sempre a última legenda.

**Logos de parceiros:** em `site/assets/parceiros/`, listados no ponto marcado LOGOS da seção `#parceiros`, cada um com `alt` igual ao nome da empresa.

**Chave do Web3Forms:** quando chegar, trocar `COLOQUE_A_CHAVE_DO_WEB3FORMS` pela chave nos dois formulários de `site/index.html`, publicar e fazer um envio de teste de cada formulário no site publicado.

**Publicar:**

```sh
git add -A && python3 scripts/checar_site.py && git commit -m "..." && git push
gh run watch --repo thiagoaires/umdiarosa   # acompanhar até terminar
```

## Domínio

`elasmerecemumdiarosa.com.br`, registrado no Registro.br em 12/12/2026 no CPF do Thiago (conta THASI425), sem provedor de serviços. Vence em 12/12/2027: a renovação é paga direto no Registro.br.

- **DNS:** servidores do próprio Registro.br, no modo avançado (zona editada no painel do domínio, em "Configurar zona DNS"). Registros: A `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; AAAA `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`; CNAME `www` → `thiagoaires.github.io`; TXT `_github-pages-challenge-thiagoaires` (verificação do GitHub; não apagar).
- **GitHub:** domínio verificado na conta (Settings → Pages → Verified domains) e ligado ao repositório com `gh api -X PUT repos/thiagoaires/umdiarosa/pages -f cname=elasmerecemumdiarosa.com.br`. O `www` e o endereço antigo redirecionam para o domínio.
- **No site:** `og:url`, `og:image` e `<link rel="canonical">` apontam para `https://elasmerecemumdiarosa.com.br/`. O `noindex` saiu das duas páginas e o `robots.txt` do `thiagoaires/thiagoaires.github.io`, que só valia para o endereço provisório, foi apagado.

## Pendências (conferir antes de dizer que algo está pronto)

- Chave do Web3Forms (cadastro em web3forms.com com o Gmail do projeto).
- Textos de Nossa História e O Projeto (hoje rascunhos), fotos, vídeos, logo e a primeira imagem de balanço.
- Nome e cidade de quem recebe o PIX: aparecem para quem paga e permitem gerar o QR code do PIX.
- WhatsApp de contato, se quiserem.
- Revisão da política de privacidade pela idealizadora.
