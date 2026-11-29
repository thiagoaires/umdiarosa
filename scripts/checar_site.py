#!/usr/bin/env python3
"""Confere o site estático em site/ antes de publicar.

Uso: python3 scripts/checar_site.py [pasta do site, padrão site/]
Sai com 0 e imprime OK quando tudo passa. Senão lista cada problema e sai com 1.
"""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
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
ACAO_FORM = "https://api.web3forms.com/submit"
CHAVE_PLACEHOLDER = "COLOQUE_A_CHAVE_DO_WEB3FORMS"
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
        if tag == "meta" and a.get("property", "").startswith("og:image"):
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


def eh_externo(url):
    partes = urlsplit(url)
    return bool(partes.scheme) or url.startswith("//")


def checar(raiz=RAIZ):
    problemas, avisos = [], []
    RAIZ = raiz
    indice = RAIZ / "index.html"
    if not indice.exists():
        return [f"não existe {indice.relative_to(RAIZ.parent)}"], avisos

    for arquivo in sorted(RAIZ.rglob("*.html")):
        nome = arquivo.relative_to(RAIZ)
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
            for campo in ("access_key", "botcheck"):
                if campo not in f["inputs"]:
                    problemas.append(f"{nome}: formulário {i} sem o campo {campo}")
            if f["inputs"].get("access_key") == CHAVE_PLACEHOLDER:
                avisos.append(f"{nome}: formulário {i} ainda usa a chave placeholder do Web3Forms")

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
