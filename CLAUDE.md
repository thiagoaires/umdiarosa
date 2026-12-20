# Site do Elas Merecem um Dia Rosa

Site estático do projeto social Elas Merecem um Dia Rosa. A idealizadora manda o material (textos, fotos, balanços) e o Thiago pede a atualização ao Claude nesta pasta. Não há CMS.

- Repositório: `thiagoaires/umdiarosa` (público). Cada push em `main` publica pela Vercel (ver "Hospedagem").
- Endereço: https://elasmerecemumdiarosa.com.br/ (ver "Domínio"). O endereço provisório antigo, https://www.thiagoaires.com/umdiarosa/, redireciona para ele.
- Desenho aprovado: `docs/superpowers/specs/2026-11-29-site-design.md`. Direção visual: `design-landing-page.md`.

## Situação em 29/11/2026: versão final no ar (domínio próprio e hospedagem na Vercel desde 13/12/2026)

Visual "A com as seções da B", escolhido pelo Thiago no visual companion (maquetes em `.superpowers/brainstorm/`). Todo o CSS fica em `site/styles.css`, usado pelas duas páginas. Seções da página inicial: `#inicio`, Ela cuida de tantos universos, `#nossa-historia` (relato tirado dos vídeos), `#por-que-nasceu` (vídeos), `#o-projeto`, `#nossas-acoes` (Outubro Rosa, palestra na BroadTec, os dois dias do "Elas Merecem Celebrar" e a faixa do Instagram), `#prestacao-de-contas`, `#como-ajudar` (PIX, Doe produtos, formulário de voluntário), `#parceiros` (convite e formulário `#proposta`) e `#contato` (rodapé). O menu do celular abre pelo botão "Menu" (`script.js`).

Respostas da idealizadora (29/11/2026):
- **Fotos:** nenhuma pessoa além da Tainara e da Carol tem autorização de uso de imagem. Todo rosto de participante ou de terceiro (inclusive funcionários de empresas parceiras) é borrado antes de publicar. Ela vai começar a colher o termo de autorização no próximo encontro e talvez consiga algumas da ação anterior.
- **Vídeos:** os três vídeos longos (IMG_5276, IMG_5278, IMG_5280) são da Carol, da Tainara e da Leidy e entram em Nossa história, contando por que o projeto nasceu.
- **Lema:** três palavras: Cuidar, Conectar, Inspirar.

Como borrar rostos: `scripts/borrar_rostos.py` (comandos `marcar` e `borrar`, explicados no próprio arquivo). Por dentro, ele faz isto: detectar rostos com o Vision do macOS (Swift, `VNDetectFaceRectanglesRequest`) na foto inteira e em pedaços ampliados, conferir cada rosto numerado a olho, acrescentar à mão os que escaparem (perfil, rosto pequeno) e borrar com máscara elíptica (`-compose CopyOpacity`). Foto em que não dá para garantir todos os rostos fica de fora. Os arquivos borrados terminam em `-b.jpg`.

As fotos com rosto sem borrar ficaram públicas entre 15:55 e 16:43 de 29/11/2026. Em 29/11 o histórico foi reescrito (`git filter-branch`, com autorização do Thiago) e enviado à força, e os artefatos de publicação com essas fotos foram apagados. Os commits antigos (`bea6515`, `66770c3`, `b754a07`, `720d208`, `3279ea9`) ainda podem ser abertos pelo endereço exato até o suporte do GitHub limpá-los ou o repositório ser recriado.

Ainda falta: o primeiro balanço do mês.

**Atualização de 20/12/2026** (pedido da idealizadora, repassado pelo Thiago): todas as pessoas nas fotos das ações de outubro (Outubro Rosa, 23/10) e de dezembro (Elas Merecem Celebrar, 04/12 no Monte Azul e 10/12 no Lar Divina Misericórdia) têm direito de uso de imagem. As fotos de outubro voltaram sem borrão (os arquivos `-b.jpg` saíram) e as de dezembro entraram sem borrar, em álbuns (`ul.album`) dentro de `#nossas-acoes`. O cartão "Em breve" e a chamada de doações para o Elas Merecem Celebrar saíram, porque os dois dias já aconteceram. O Instagram ganhou um item no menu (`.nav-insta`) e uma faixa no fim de `#nossas-acoes` (`.insta-faixa`).

No mesmo dia, da pasta "Site" do Drive: a capa passou a ser `capa-celebrar.jpg` (Tainara e Carol na abertura do 04/12, etiqueta "Elas Merecem Celebrar, 4 de dezembro de 2026"), o convite aos parceiros ganhou o card `convite-parceiros.jpg` (imagem com texto: aparece inteira, e o texto está no `alt`) e os três vídeos foram trocados pelas versões editadas, com capas e legendas novas.

## Regras

- Nunca inventar números, datas, nomes de parceiros, depoimentos ou histórias. Texto que não veio da idealizadora entra como rascunho, marcado com `<!-- RASCUNHO: revisar -->`.
- Rosto de participante ou de terceiro só aparece com termo de autorização assinado; sem termo, borrar (ver Situação). As ações de outubro e dezembro de 2026 estão autorizadas. Na dúvida, perguntar ao Thiago antes de publicar.
- Caminhos sempre relativos (`assets/...`, nunca `/assets/...`): o verificador recusa caminho absoluto, e assim o site funciona tanto no domínio quanto numa subpasta.
- O lema tem três palavras: Cuidar, Conectar, Inspirar. A cursiva (Parisienne) fica para palavras de destaque e nomes; botões, contatos e instruções ficam na fonte simples.
- Antes de cada commit: `git add -A` e depois `python3 scripts/checar_site.py` precisa terminar em `OK` (ele acusa arquivo de `site/` fora do git e foto com EXIF). Ao mexer nos scripts de `scripts/`, rodar também `python3 -m unittest discover -s tests`.
- O `.gitignore` global do Thiago ignora `*.js`; o `.gitignore` do projeto desfaz isso com `!*.js`. Não remover.

## Arquivos

- `site/index.html` — a página inteira. Seções em ordem: `#inicio`, `#nossa-historia`, `#o-projeto`, `#nossas-acoes`, `#prestacao-de-contas`, `#como-ajudar`, `#parceiros`, `#contato`.
- `site/privacidade.html` — política de privacidade.
- `site/styles.css` — todos os estilos; cores e medidas em `:root`.
- `site/script.js` — menu do celular, botão "Copiar PIX" e envio dos formulários.
- `site/api/contato.js` — Vercel Function que recebe os dois formulários e manda o e-mail (ver "Formulários").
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
- **Nossas ações:** cada ação é um `<article class="evento">`. Para um álbum, copiar um dos de dezembro: `<ul class="album">` com 9 fotos, a primeira em destaque (2×2), cada miniatura (`-p.jpg`, `--maximo 800`) com link para a foto grande; com 9 fotos a grade fecha certinho em 6, 4 e 3 colunas. Manter a linha "Uso de imagem autorizado." depois dos eventos e a faixa do Instagram no fim.

**Material no Drive:** a idealizadora sobe tudo na pasta "Elas Merecem" (https://drive.google.com/drive/folders/1odYQaYoTRl_SYlXIDcbU7wMSKex3bj-Y), uma subpasta por ação. O conector do Google Drive baixa arquivo por arquivo (`download_file_content`): HEIC chega como `.bin` sem passar pelo contexto e JPEG chega como imagem, então para muitas fotos dividir entre agentes, salvar fora do repositório e escolher por folhas de contato (`magick montage`). O conector recusa arquivos acima de 10 MB (os vídeos): esses foram baixados pelo Chrome, abrindo `https://drive.usercontent.google.com/download?id=ID&export=download` e clicando em "Fazer o download mesmo assim" (vão para `~/Downloads`).

**Balanço do mês:** salvar como `site/assets/balancos/AAAA-MM.jpg` com o `preparar_foto.py`. Usar a estrutura do comentário BALANÇO: a imagem do mês mais recente em destaque, com `alt` transcrevendo os números principais (o que entrou e como foi usado), e o mês anterior passando para a lista "Meses anteriores".

**Vídeos (seção `#por-que-nasceu`):** ficam no próprio site, em `site/assets/videos/`, com `preload="none"` e capa em `site/assets/fotos/video-NOME.jpg`. O vídeo de iPhone guarda a localização: converter sempre com `ffmpeg -i ORIGINAL.MOV -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 -vf scale=540:960 -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -ac 1 -movflags +faststart site/assets/videos/NOME.mp4` (o verificador recusa vídeo com localização). Hoje: as versões editadas que a idealizadora pôs na pasta "Site" do Drive em 17/12/2026 (Tainara Oliveira 1 min 57 s, Carol Barbosa 1 min 19 s, Leidy Aquino 1 min 14 s; os originais eram IMG_5280, IMG_5276 e IMG_5278). Ao trocar um vídeo, atualizar a duração no `aria-label` e no `<time>`. Na revisão da legenda, o modelo escreve "Leide": o nome é Leidy. Legendas em `NOME.vtt`, ligadas por `<track kind="captions" default>`: geradas com o whisper.cpp (`whisper-cli -m ~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin -f AUDIO.wav -l pt -ovtt -ml 48 -sow`, áudio em WAV 16 kHz mono) e revisadas à mão. O modelo costuma inventar um crédito de legenda no silêncio do fim: conferir sempre a última legenda.

**Logos de parceiros:** em `site/assets/parceiros/`, listados no ponto marcado LOGOS da seção `#parceiros`, cada um com `alt` igual ao nome da empresa.

**Formulários:** campo novo ou renomeado em `site/index.html` precisa entrar também na lista `campos` do formulário em `site/api/contato.js`, senão não aparece no e-mail. Depois de publicar, fazer um envio de teste de cada formulário no site publicado.

**Publicar:**

```sh
git add -A && python3 scripts/checar_site.py && git commit -m "..." && git push
gh api repos/thiagoaires/umdiarosa/commits/main/status --jq '.statuses[] | {context, state, target_url}'   # Vercel: repetir até "success"
```

A Vercel publica mesmo que o verificador falhe; por isso ele roda antes do commit. Depois do push, conferir https://elasmerecemumdiarosa.com.br/ no navegador.

## Hospedagem

Vercel, projeto `elasmerecemumdiarosa` no time "Thiago's projects" (plano Pro, pago pelo Thiago; o mesmo time hospeda os sites do Dr. Vitor). Ligado ao repositório: cada push em `main` publica a pasta `site/` em produção, sem etapa de build. Endereço da Vercel: https://elasmerecemumdiarosa.vercel.app/.

- **Domínios no projeto:** `elasmerecemumdiarosa.com.br` (produção) e `www.elasmerecemumdiarosa.com.br` (redireciona com 308 para o domínio sem www).
- **Mudanças na Vercel** (domínios, configurações, novo projeto) são feitas pelo painel em vercel.com: o conector MCP da Vercel não tem permissão para criar projeto e não enxerga este projeto, e ações sensíveis pedem o código do autenticador do Thiago.
- **GitHub Pages:** ficou só para o endereço provisório antigo. O workflow `.github/workflows/pages.yml` roda o verificador e publica lá a página de `endereco-antigo/index.html` (como `index.html`, `privacidade.html` e `404.html`), que leva quem abrir https://www.thiagoaires.com/umdiarosa/ para a mesma página no domínio. O domínio próprio saiu das configurações do GitHub Pages em 13/12/2026, depois de expirar o cache de 1 hora do DNS antigo: não recolocar. O passo de publicar (`deploy-pages`) às vezes falha por tempo esgotado do lado do GitHub; isso só afeta o endereço antigo, e o push seguinte publica de novo.

## Formulários

Os dois formulários (voluntário, com `formulario=voluntario`, e proposta de parceria, com `formulario=parceria`) enviam para `api/contato`, a Vercel Function `site/api/contato.js`. Ela confere os campos, ignora quem marca o campo escondido `botcheck` (robôs) e manda um e-mail para elasmerecemumdiarosa@gmail.com pelo Resend, de `site@elasmerecemumdiarosa.com.br`, com "Responder" indo para o e-mail de quem preencheu. Erros de envio aparecem nos logs da função, no painel da Vercel.

- **Resend:** integração do Marketplace da Vercel no time "Thiago's projects", recurso `elasmerecem-email` (plano gratuito: 3.000 e-mails por mês, 100 por dia; região São Paulo), ligado ao projeto, que recebe `RESEND_API_KEY` e `RESEND_EMAIL_DOMAIN` (Production e Preview). O recurso `vitor-nunes-email`, na mesma integração, é do Dr. Vitor: não mexer. Os dois ficam na mesma conta do Resend ("makarrao"), que lista os e-mails dos dois sites e divide entre eles o limite do plano gratuito. Painel: Vercel → Integrations → Resend, ou resend.com, em Emails (cada envio, com o status "Delivered" quando o Gmail aceitou).
- **Domínio no Resend:** `elasmerecemumdiarosa.com.br`, verificado em 13/12/2026 pelos registros do DNS listados em "Domínio". No mesmo dia, um envio de teste de cada formulário no site publicado chegou ao Gmail do projeto.
- **Testar sem mandar e-mail:** `site/api/contato.js` roda no Node 24 com `fetch` simulado (o teste usado em 13/12/2026 não ficou no repositório).

## Domínio

`elasmerecemumdiarosa.com.br`, registrado no Registro.br em 12/12/2026 no CPF do Thiago (conta THASI425), sem provedor de serviços. Vence em 12/12/2027: a renovação é paga direto no Registro.br.

- **DNS:** servidores do próprio Registro.br, no modo avançado (zona editada no painel do domínio, em "Configurar zona DNS"). Registros, como a Vercel pediu: A `216.150.1.1`; CNAME `www` → `21264f9bf5f5c625.vercel-dns-016.com`; e TXT `_github-pages-challenge-thiagoaires` (verificação do domínio na conta do GitHub, que impede outra conta de usá-lo no GitHub Pages; não apagar). Sem AAAA. Para o Resend mandar e-mail (incluídos em 13/12/2026; não apagar): TXT `resend._domainkey` (chave DKIM, `p=MIGf…AQAB`), CNAME `send` → `send.forge.rmta.net`, CNAME `rsend` → `rsend-sae1.forge.rmta.net` e TXT `_dmarc` → `v=DMARC1; p=none;`. O Registro.br recusa trocar um CNAME numa vez só ("Conflito em Record CNAME"): apagar o antigo, salvar, e só então incluir o novo.
- **Até 13/12/2026** o domínio apontava para o GitHub Pages: 4 A `185.199.108-111.153`, 4 AAAA `2606:50c0:8000-8003::153` e CNAME `www` → `thiagoaires.github.io`.
- **No site:** `og:url`, `og:image` e `<link rel="canonical">` apontam para `https://elasmerecemumdiarosa.com.br/`. O `noindex` saiu das duas páginas e o `robots.txt` do `thiagoaires/thiagoaires.github.io`, que só valia para o endereço provisório, foi apagado.

## Pendências (conferir antes de dizer que algo está pronto)

- Textos de Nossa História e O Projeto (hoje rascunhos), fotos, vídeos, logo e a primeira imagem de balanço.
- Nome e cidade de quem recebe o PIX: aparecem para quem paga e permitem gerar o QR code do PIX.
- WhatsApp de contato, se quiserem.
- Revisão da política de privacidade pela idealizadora.
