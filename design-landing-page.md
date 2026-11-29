# Elas Merecem um Dia Rosa — direção de design da landing page

Anotações de 17/11/2026 sobre qual layout do [getdesign.md](https://getdesign.md/) usar como base para o site do projeto.

## Recomendação

Usar o **Oura** como base e trocar as cores pelas do projeto.

O getdesign.md é um catálogo de cerca de 80 arquivos `DESIGN.md`, cada um descrevendo o estilo visual de um site conhecido (cores, fontes, espaçamentos, botões). Você entrega o arquivo para uma IA de programação e ela monta as páginas seguindo aquele estilo.

## O projeto

- **Nome:** Elas Merecem um Dia Rosa — Projeto Social
- **Instagram:** [@elasmerecem_umdiarosa](https://www.instagram.com/elasmerecem_umdiarosa/)
- **Bio:** acolhimento, saúde e autoestima feminina; encontros que cuidam, conectam e fortalecem; além do Outubro Rosa.
- **Público:** mulheres em vulnerabilidade social vítimas do câncer de mama, além de apoiadores e empresas parceiras.
- **Pilares:** Cuidar, Conectar, Inspirar.
- **Lema:** "Cuidar".

## Identidade visual que o Instagram já tem

Observada no perfil e nos 9 posts mais recentes.

- **Fundo:** rosa bem claro, quase branco, com manchas suaves em aquarela.
- **Cores:** magenta/framboesa nos destaques e vinho escuro nos textos.
- **Tipografia:** títulos em serifa elegante, uma ou duas palavras em letra cursiva ("Cuidar", "por aí?", "ser cuidada?") e texto corrido em fonte sem serifa.
- **Formas:** faixas e botões em formato de pílula, corações em traço fino e ilustrações em linha (o perfil da mulher do logo).
- **Fotos:** registros das ações, com rostos borrados e aviso de "uso de imagem autorizado".

## Por que o Oura

- **Mesma estrutura visual.** Fundo quente e claro, títulos grandes em serifa leve, botões em pílula e cartões bem arredondados (24px), que é o que os posts já fazem.
- **Mesmo clima.** Calmo e editorial, com muito respiro e uma única cor de ação.
- **Fotografia em destaque.** O layout dá espaço para fotos grandes das ações e das pessoas.

### Por que não o Airbnb

Foi a primeira sugestão, antes de ver o Instagram: tom acolhedor, foco em fotos e um acento rosa-avermelhado (`#ff385c`). Depois de ver a identidade do projeto, ficou em segundo lugar, porque é todo em fonte sem serifa, com fundo branco puro e botões pouco arredondados. O site pareceria de outra marca.

### O que evitar

Designs escuros ou com cara de tecnologia (Linear, Vercel, Stripe, Revolut, SpaceX e parecidos). Passam frieza para esse público.

## Ajustes sobre o Oura

| Item | No Oura | Trocar por |
|---|---|---|
| Fundo | creme `#f7f1e8` | rosa-claro, perto de `#fdeef2` |
| Cor de ação (botões) | azul `#2a72de` | magenta, perto de `#c2185b` |
| Texto e títulos | preto-quente `#1c1b1a` | vinho, perto de `#7a1040` |
| Tons de apoio | terrosos (ouro, oliva, sálvia) | tons de rosa e um dourado discreto |
| Título | serifa (Fraunces ou Newsreader) | manter; combina com a serifa dos posts |
| Destaque | não tem | cursiva (Allura ou Parisienne) em uma ou duas palavras por seção |

Os códigos de cor do projeto são estimativas a olho, feitas a partir de capturas de tela do Instagram. O ideal é pegar os valores exatos no arquivo original das artes.

## Cuidados

- **Cursiva só como enfeite.** É difícil de ler para quem tem baixa escolaridade ou vista cansada. Botões, telefone, endereço e instruções ficam sempre na fonte simples.
- **Contraste dos botões.** Texto branco sobre magenta escuro funciona; rosa-claro sobre rosa-claro não.
- **Fotos com autorização.** Manter no site o cuidado que já existe nos posts: rostos borrados quando não houver consentimento e aviso de uso de imagem autorizado.
- **Celular primeiro.** Boa parte do público vai acessar por celular simples, então a página precisa ser leve e com botões grandes.
- **Não copiar a marca do Oura.** O arquivo traz o estilo visual, não o logo nem as fontes proprietárias. Usar as fontes abertas indicadas acima.

## Seções sugeridas

Seguem o que o próprio Instagram já organiza nos destaques (Apoie, Já fizemos, Acolhimentos) e nos posts.

1. **Abertura:** logo, lema e dois botões — "Quero apoiar" e "Preciso de acolhimento".
2. **Quem somos:** texto curto e os três pilares.
3. **Já fizemos:** fotos das ações realizadas.
4. **Convite aos parceiros:** como empresas e instituições podem participar.
5. **Próxima ação e contato:** data do próximo encontro e canais de contato.

## Como aplicar

Na raiz do projeto do site:

```
npx getdesign@latest add oura
```

Depois, pedir à IA de programação para seguir o `DESIGN.md` com as trocas da tabela de ajustes.

O arquivo do Oura parece gratuito, mas a página não mostra o preço de forma explícita. O site também vende itens à parte (Catalog Pass, Website Starter Kit), que não são necessários.

## Domínio

O nome completo do projeto é longo para um endereço de site. Recomendação: **umdiarosa.com.br**. Está livre, é metade do nome real do projeto e já aparece no @ do Instagram.

O óbvio, `elasmerecem.com.br`, já está registrado desde fevereiro de 2024 e vence em fevereiro de 2027.

Livres em 17/11/2026, entre 23 nomes consultados no Registro.br:

| Domínio | Letras | Observação |
|---|---|---|
| `umdiarosa.com.br` | 9 | Parte do nome e do @; fácil de falar e de lembrar |
| `merecem.com.br` | 7 | O mais curto, mas sozinho não diz do que se trata |
| `cuidarosa.com.br` | 9 | Junta o lema "Cuidar" com "rosa"; pode ser lido como "cuida rosa" |
| `merecerosa.com.br` | 10 | Mesma ideia, com "merece" |
| `acolherosa.com.br` | 10 | Puxa o "acolhimento" da bio |
| `cuidardelas.com.br` | 11 | Claro, mas perde o "rosa" |

Outros livres, mais longos ou menos diretos: `merecemrosa`, `projetodiarosa`, `alemdooutubro`, `elascuidam`, `abracorosa`, `rosaoanotodo`, `rosatodoano`, `elasmerecemrosa`, `elasmerecemcuidado` e `cuidarelas` (todos `.com.br`).

Ocupados: `elasmerecem`, `diarosa`, `elasrosa`, `elamerece`, `alemdorosa`, `todorosa` e `porelas` (todos `.com.br`).

A consulta mostra só a disponibilidade naquele momento; nada foi reservado. O registro é feito no [registro.br](https://registro.br/) com CPF ou CNPJ.

## Fontes

- Disponibilidade de domínios: <https://registro.br/>
- Catálogo: <https://getdesign.md/>
- Oura: <https://getdesign.md/oura/design-md>
- Airbnb: <https://getdesign.md/airbnb/design-md>
- Instagram do projeto: <https://www.instagram.com/elasmerecem_umdiarosa/>
