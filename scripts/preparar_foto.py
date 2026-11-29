#!/usr/bin/env python3
"""Prepara uma foto para o site: gira conforme o celular, reduz e apaga os metadados.

Fotos de celular guardam no EXIF a localização (GPS) de onde foram tiradas. Este
script remove EXIF, XMP, IPTC e comentários, mantendo só a imagem e o perfil de cor.

Uso: python3 scripts/preparar_foto.py ORIGINAL DESTINO.jpg [--maximo 1600] [--qualidade 80]
Imprime as dimensões finais no formato width="..." height="..." para colar na <img>.
Aceita qualquer formato que o sips do macOS lê (JPEG, HEIC, PNG...).
"""

import argparse
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

# Segmentos JPEG que podem identificar pessoas ou lugares: APP1 (EXIF/XMP), APP13 (IPTC), COM.
SEGMENTOS_REMOVIDOS = {0xE1, 0xED, 0xFE}

# Orientação EXIF -> argumentos do sips que deixam os pixels na posição certa.
GIROS = {
    2: ["-f", "horizontal"],
    3: ["-r", "180"],
    4: ["-f", "vertical"],
    5: ["-r", "90", "-f", "horizontal"],
    6: ["-r", "90"],
    7: ["-r", "270", "-f", "horizontal"],
    8: ["-r", "270"],
}


def segmentos(dados):
    """Gera (marcador, início, fim) de cada segmento antes da imagem comprimida."""
    i = 2
    while i + 4 <= len(dados) and dados[i] == 0xFF and dados[i + 1] != 0xDA:
        tamanho = struct.unpack(">H", dados[i + 2:i + 4])[0]
        yield dados[i + 1], i, i + 2 + tamanho
        i += 2 + tamanho


def orientacao(dados):
    """Valor da tag Orientation (0x0112) do EXIF, ou 1 se não houver."""
    for marcador, inicio, fim in segmentos(dados):
        if marcador != 0xE1 or dados[inicio + 4:inicio + 10] != b"Exif\x00\x00":
            continue
        tiff = dados[inicio + 10:fim]
        ordem = "<" if tiff[:2] == b"II" else ">"
        (ifd,) = struct.unpack(ordem + "I", tiff[4:8])
        (quantos,) = struct.unpack(ordem + "H", tiff[ifd:ifd + 2])
        for n in range(quantos):
            entrada = tiff[ifd + 2 + 12 * n:ifd + 14 + 12 * n]
            tag, _tipo, _qtd = struct.unpack(ordem + "HHI", entrada[:8])
            if tag == 0x0112:
                return struct.unpack(ordem + "H", entrada[8:10])[0]
    return 1


def sem_metadados(dados):
    saida = bytearray(dados[:2])
    ultimo = 2
    for marcador, inicio, fim in segmentos(dados):
        if marcador not in SEGMENTOS_REMOVIDOS:
            saida += dados[inicio:fim]
        ultimo = fim
    return bytes(saida + dados[ultimo:])


def sips(*args):
    return subprocess.run(["sips", *map(str, args)], check=True, capture_output=True, text=True).stdout


def dimensoes(caminho):
    saida = sips("-g", "pixelWidth", "-g", "pixelHeight", caminho)
    largura, altura = (int(l.split()[-1]) for l in saida.splitlines() if "pixel" in l)
    return largura, altura


def preparar(origem, destino, maximo, qualidade):
    with tempfile.TemporaryDirectory() as tmp:
        convertida = Path(tmp) / "convertida.jpg"
        sips("-s", "format", "jpeg", origem, "--out", convertida)
        giro = GIROS.get(orientacao(convertida.read_bytes()), [])

        final = Path(tmp) / "final.jpg"
        reduzir = ["-Z", maximo] if max(dimensoes(convertida)) > maximo else []
        sips(*giro, *reduzir, "-s", "formatOptions", qualidade, convertida, "--out", final)

        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(sem_metadados(final.read_bytes()))
    return dimensoes(destino)


def main():
    leitor = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    leitor.add_argument("origem", type=Path)
    leitor.add_argument("destino", type=Path)
    leitor.add_argument("--maximo", type=int, default=1600, help="maior lado em pixels (padrão 1600)")
    leitor.add_argument("--qualidade", type=int, default=80, help="qualidade JPEG de 0 a 100 (padrão 80)")
    args = leitor.parse_args()

    if not args.origem.exists():
        sys.exit(f"não encontrei {args.origem}")
    largura, altura = preparar(args.origem, args.destino, args.maximo, args.qualidade)
    print(f'{args.destino}: width="{largura}" height="{altura}"')


if __name__ == "__main__":
    main()
