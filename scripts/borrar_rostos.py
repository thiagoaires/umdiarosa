#!/usr/bin/env python3
"""Borra rostos de participantes e terceiros nas fotos do site (macOS: Vision + ImageMagick).

1. Marcar:  python3 scripts/borrar_rostos.py marcar FOTO.jpg
   Detecta os rostos (na foto inteira e em pedaços ampliados, para pegar rostos pequenos),
   grava FOTO-rostos.png com cada rosto numerado e imprime as caixas. Confira a imagem a olho:
   veja quais números são da Tainara ou da Carol e se algum rosto ficou sem caixa.

2. Borrar: python3 scripts/borrar_rostos.py borrar FOTO.jpg SAIDA-b.jpg --manter 1,4 --extra 0,585,60,85
   Borra todos os rostos detectados menos os de --manter, mais as caixas --extra (x,y,largura,altura)
   marcadas à mão. Confira o resultado a olho antes de publicar. Foto em que não dá para garantir
   todos os rostos não vai para o site.

Use sempre uma foto já passada pelo preparar_foto.py (girada e sem metadados).
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

SWIFT = Path(__file__).with_name("rostos.swift")


def detector():
    """Compila o detector uma vez por execução numa pasta temporária."""
    pasta = Path(tempfile.mkdtemp())
    binario = pasta / "rostos"
    subprocess.run(["swiftc", "-O", str(SWIFT), "-o", str(binario)], check=True, capture_output=True)
    return binario


def detectar(binario, caminho):
    saida = subprocess.run([str(binario), str(caminho)], capture_output=True, text=True, check=True).stdout
    return [tuple(map(int, l.split())) for l in saida.splitlines() if l.strip()]


def tamanho(caminho):
    l, a = subprocess.run(["magick", "identify", "-format", "%w %h", str(caminho)],
                          capture_output=True, text=True, check=True).stdout.split()
    return int(l), int(a)


def sobrepoe(a, b):
    ix = max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    return ix * iy > 0.3 * min(a[2] * a[3], b[2] * b[3])


def rostos(binario, foto, grade=3, zoom=3):
    achados = detectar(binario, foto)
    largura, altura = tamanho(foto)
    px, py = largura / grade, altura / grade
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(grade):
            for j in range(grade):
                x0, y0 = max(0, int(i * px - px * 0.25)), max(0, int(j * py - py * 0.25))
                w, h = min(largura - x0, int(px * 1.5)), min(altura - y0, int(py * 1.5))
                pedaco = Path(tmp) / f"p{i}{j}.png"
                subprocess.run(["magick", str(foto), "-crop", f"{w}x{h}+{x0}+{y0}", "+repage",
                                "-resize", f"{zoom * 100}%", str(pedaco)], check=True)
                for x, y, l, a in detectar(binario, pedaco):
                    novo = (x0 + x // zoom, y0 + y // zoom, l // zoom, a // zoom)
                    if not any(sobrepoe(novo, r) for r in achados):
                        achados.append(novo)
    return achados


def marcar(foto, caixas):
    args = []
    for n, (x, y, l, a) in enumerate(caixas, 1):
        args += ["-stroke", "#00e5ff", "-strokewidth", "3", "-fill", "none", "-draw", f"rectangle {x},{y} {x + l},{y + a}",
                 "-stroke", "none", "-fill", "yellow", "-pointsize", "26", "-annotate", f"+{x}+{y - 4}", str(n)]
    destino = foto.with_name(foto.stem + "-rostos.png")
    subprocess.run(["magick", str(foto), *args, str(destino)], check=True)
    return destino


def borrar(foto, saida, caixas):
    maior = max(c[2] for c in caixas)
    sigma = max(18, min(45, round(maior * 0.25)))
    elipses = []
    for x, y, l, a in caixas:
        elipses += ["-draw", f"ellipse {x + l / 2:.0f},{y + a / 2 - a * 0.05:.0f} {l * 0.8:.0f},{a * 0.95:.0f} 0,360"]
    with tempfile.TemporaryDirectory() as tmp:
        mascara = Path(tmp) / "mascara.png"
        subprocess.run(["magick", str(foto), "-fill", "black", "-colorize", "100", "-fill", "white", *elipses,
                        "-blur", "0x6", "-colorspace", "gray", str(mascara)], check=True)
        subprocess.run(["magick", str(foto),
                        "(", str(foto), "-blur", f"0x{sigma}", str(mascara), "-alpha", "off",
                        "-compose", "CopyOpacity", "-composite", ")",
                        "-compose", "over", "-composite", "-strip", "-quality", "80", str(saida)], check=True)


def caixa(texto):
    partes = [int(v) for v in texto.split(",")]
    if len(partes) != 4:
        raise argparse.ArgumentTypeError("use x,y,largura,altura")
    return tuple(partes)


def main():
    leitor = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = leitor.add_subparsers(dest="comando", required=True)
    m = sub.add_parser("marcar")
    m.add_argument("foto", type=Path)
    b = sub.add_parser("borrar")
    b.add_argument("foto", type=Path)
    b.add_argument("saida", type=Path)
    b.add_argument("--manter", default="", help="números dos rostos que ficam nítidos, ex.: 1,4")
    b.add_argument("--extra", type=caixa, action="append", default=[], help="caixa a mais: x,y,largura,altura")
    args = leitor.parse_args()

    binario = detector()
    caixas = rostos(binario, args.foto)
    if args.comando == "marcar":
        for n, c in enumerate(caixas, 1):
            print(n, *c)
        print("marcada:", marcar(args.foto, caixas))
        return
    manter = {int(n) for n in args.manter.split(",") if n.strip()}
    borrar_estas = [c for n, c in enumerate(caixas, 1) if n not in manter] + args.extra
    if not borrar_estas:
        sys.exit("nenhum rosto para borrar")
    borrar(args.foto, args.saida, borrar_estas)
    print(f"{args.saida}: {len(borrar_estas)} rostos borrados, mantidos {sorted(manter)}")


if __name__ == "__main__":
    main()
