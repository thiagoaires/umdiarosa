#!/usr/bin/env python3
"""Confere o site estático em site/ antes de publicar.

Uso: python3 scripts/checar_site.py [pasta do site, padrão site/]
Sai com 0 e imprime OK quando tudo passa. Senão lista cada problema e sai com 1.
"""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import subprocess
import sys

RAIZ = Path(__file__).resolve().parent.parent / "site"

IDS_OBRIGATORIOS = [
    "inicio",
    "nossa-historia",
    "o-projeto",
    "nossas-acoes",
    "prestacao-de-contas",
    "como-ajudar",
    "parceiros",
    "contato",
]
EMAIL_PIX = "elasmerecemumdiarosa@gmail.com"
ACAO_FORM = "api/contato"  # Vercel Function em site/api/contato.js, que manda o e-mail pelo Resend
TIPOS_DE_FORMULARIO = {"voluntario", "parceria"}
ATRIBUTOS_DE_ARQUIVO = {"src", "href", "poster"}


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.ids = set()
        self.ancoras = []
        self.recursos = []
        self.imgs_sem_alt = 0
        self.forms = []
        self._form = None
        self.texto = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "img" and a.get("alt") is None:
            self.imgs_sem_alt += 1
        for nome in ATRIBUTOS_DE_ARQUIVO:
            valor = a.get(nome)
            if valor is None:
                continue
            if valor.startswith("#"):
                if len(valor) > 1:
                    self.ancoras.append(valor[1:])
            else:
                self.recursos.append(valor)
        if tag == "meta" and a.get("property") == "og:image":
            self.recursos.append(a.get("content", ""))
        if tag == "form":
            self._form = {"action": a.get("action"), "method": (a.get("method") or "").lower(), "inputs": {}}
            self.forms.append(self._form)
        if tag == "input" and self._form is not None and a.get("name"):
            self._form["inputs"][a["name"]] = a.get("value", "")

    def handle_endtag(self, tag):
        if tag == "form":
            self._form = None

    def handle_data(self, data):
        self.texto.append(data)


def arquivos_no_git(raiz):
    """Caminhos absolutos dos arquivos rastreados pelo git, ou None fora de um repositório."""
    try:
        saida = subprocess.run(
            ["git", "-C", str(raiz), "ls-files", "-z", "--full-name"],
            capture_output=True, check=True,
        ).stdout
        topo = subprocess.run(
            ["git", "-C", str(raiz), "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return {(Path(topo) / nome).resolve() for nome in saida.decode().split("\0") if nome}


def tem_exif(caminho):
    """True se o JPEG tem um bloco EXIF (APP1), que pode guardar a localização da foto."""
    dados = caminho.read_bytes()
    if dados[:2] != b"\xff\xd8":
        return False
    i = 2
    while i + 4 <= len(dados) and dados[i] == 0xFF:
        marcador = dados[i + 1]
        if marcador == 0xDA:  # início da imagem comprimida: acabaram os metadados
            break
        tamanho = int.from_bytes(dados[i + 2:i + 4], "big")
        if marcador == 0xE1 and dados[i + 4:i + 10] == b"Exif\x00\x00":
            return True
        i += 2 + tamanho
    return False


def video_com_localizacao(caminho):
    """True se o vídeo guarda a localização de onde foi gravado (iPhone: ISO6709; QuickTime: átomo ©xyz).

    Procura fora dos dados de mídia (átomos mdat): no vídeo comprimido os bytes ©xyz
    podem aparecer por acaso, sem ser localização.
    """
    dados = caminho.read_bytes()
    return any(marca in trecho for trecho in fora_de_mdat(dados) for marca in (b"ISO6709", b"\xa9xyz"))


def fora_de_mdat(dados):
    """Trechos do arquivo MP4/QuickTime fora dos átomos mdat de nível superior.

    Se a estrutura não for a esperada, devolve o resto do arquivo inteiro (na dúvida, procura em tudo).
    """
    i = 0
    while i + 8 <= len(dados):
        tamanho = int.from_bytes(dados[i:i + 4], "big")
        cabecalho = 8
        if tamanho == 1 and i + 16 <= len(dados):
            tamanho, cabecalho = int.from_bytes(dados[i + 8:i + 16], "big"), 16
        elif tamanho == 0:
            tamanho = len(dados) - i
        if tamanho < cabecalho or i + tamanho > len(dados):
            yield dados[i:]
            return
        if dados[i + 4:i + 8] != b"mdat":
            yield dados[i:i + tamanho]
        i += tamanho
    yield dados[i:]


def eh_externo(url):
    partes = urlsplit(url)
    return bool(partes.scheme) or url.startswith("//")


def checar(raiz=RAIZ):
    problemas, avisos = [], []
    indice = raiz / "index.html"
    if not indice.exists():
        return [f"não existe {indice.relative_to(raiz.parent)}"], avisos

    rastreados = arquivos_no_git(raiz)
    for arquivo in sorted(raiz.rglob("*")):
        if not arquivo.is_file() or arquivo.name == ".DS_Store":
            continue
        nome = arquivo.relative_to(raiz)
        if rastreados is not None and arquivo.resolve() not in rastreados:
            problemas.append(f"{nome}: existe mas não está no git (confira o .gitignore) e não seria publicado")
        if arquivo.suffix.lower() in {".jpg", ".jpeg"} and tem_exif(arquivo):
            problemas.append(f"{nome}: foto com metadados EXIF, que podem incluir a localização; use scripts/preparar_foto.py")
        if arquivo.suffix.lower() in {".mp4", ".mov", ".m4v"} and video_com_localizacao(arquivo):
            problemas.append(f"{nome}: vídeo com a localização gravada; converta com ffmpeg -map_metadata -1 (ver CLAUDE.md)")

    for arquivo in sorted(raiz.rglob("*.html")):
        nome = arquivo.relative_to(raiz)
        p = Pagina()
        p.feed(arquivo.read_text(encoding="utf-8"))

        if p.lang != "pt-BR":
            problemas.append(f'{nome}: <html> precisa de lang="pt-BR" (está {p.lang!r})')
        for alvo in p.ancoras:
            if alvo not in p.ids:
                problemas.append(f"{nome}: link #{alvo} não tem destino")
        for url in p.recursos:
            if not url or eh_externo(url):
                continue
            if url.startswith("/"):
                problemas.append(f"{nome}: caminho absoluto {url!r} quebra no endereço provisório")
                continue
            caminho = unquote(urlsplit(url).path)
            if caminho and not (arquivo.parent / caminho).exists():
                problemas.append(f"{nome}: arquivo {url!r} não existe")
        if p.imgs_sem_alt:
            problemas.append(f"{nome}: {p.imgs_sem_alt} imagem(ns) sem alt")
        for i, f in enumerate(p.forms, 1):
            if f["action"] != ACAO_FORM:
                problemas.append(f"{nome}: formulário {i} precisa de action={ACAO_FORM}")
            if f["method"] != "post":
                problemas.append(f'{nome}: formulário {i} precisa de method="post"')
            for campo in ("formulario", "botcheck"):
                if campo not in f["inputs"]:
                    problemas.append(f"{nome}: formulário {i} sem o campo {campo}")
            if "formulario" in f["inputs"] and f["inputs"]["formulario"] not in TIPOS_DE_FORMULARIO:
                problemas.append(f"{nome}: formulário {i} com formulario={f['inputs']['formulario']!r}; "
                                 f"api/contato.js só conhece {sorted(TIPOS_DE_FORMULARIO)}")
        if p.forms and not (arquivo.parent / (ACAO_FORM + ".js")).exists():
            problemas.append(f"{nome}: os formulários enviam para {ACAO_FORM}, mas {ACAO_FORM}.js não existe")

        if nome == Path("index.html"):
            for id_ in IDS_OBRIGATORIOS:
                if id_ not in p.ids:
                    problemas.append(f"index.html: falta a seção #{id_}")
            if EMAIL_PIX not in "".join(p.texto):
                problemas.append(f"index.html: a chave PIX {EMAIL_PIX} não aparece no texto")

    return problemas, avisos


def main():
    problemas, avisos = checar(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ)
    for a in avisos:
        print(f"aviso: {a}")
    if problemas:
        for p in problemas:
            print(f"ERRO: {p}")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
