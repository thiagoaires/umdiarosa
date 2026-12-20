"""Testes das ferramentas do site. Rodar: python3 -m unittest discover -s tests"""

import importlib.util
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SCRIPTS = RAIZ / "scripts"


def carregar(nome):
    spec = importlib.util.spec_from_file_location(nome, SCRIPTS / f"{nome}.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


checar_site = carregar("checar_site")


def bloco_exif(orientacao):
    """APP1 EXIF com orientação e um GPS IFD (latitude 'S'), como o de uma foto de celular."""
    entradas_ifd0 = 2
    ifd0 = 8
    gps = ifd0 + 2 + entradas_ifd0 * 12 + 4
    tiff = b"MM\x00\x2a" + struct.pack(">I", ifd0)
    tiff += struct.pack(">H", entradas_ifd0)
    tiff += struct.pack(">HHI", 0x0112, 3, 1) + struct.pack(">HH", orientacao, 0)
    tiff += struct.pack(">HHII", 0x8825, 4, 1, gps)
    tiff += struct.pack(">I", 0)
    tiff += struct.pack(">H", 1) + struct.pack(">HHI", 0x0001, 2, 2) + b"S\x00\x00\x00" + struct.pack(">I", 0)
    corpo = b"Exif\x00\x00" + tiff
    return b"\xff\xe1" + struct.pack(">H", len(corpo) + 2) + corpo


def sem_app1(dados):
    """Cópia do JPEG sem nenhum bloco APP1 (o sips grava EXIF próprio)."""
    saida, i = bytearray(dados[:2]), 2
    while dados[i] == 0xFF and dados[i + 1] != 0xDA:
        tamanho = struct.unpack(">H", dados[i + 2:i + 4])[0]
        if dados[i + 1] != 0xE1:
            saida += dados[i:i + 2 + tamanho]
        i += 2 + tamanho
    return bytes(saida + dados[i:])


def foto_de_celular(pasta, largura, altura, orientacao):
    """JPEG largura x altura com EXIF de orientação e localização."""
    base = pasta / "base.jpg"
    subprocess.run(
        ["sips", "-s", "format", "jpeg", "-z", str(altura), str(largura),
         str(RAIZ / "site/assets/og.jpg"), "--out", str(base)],
        check=True, capture_output=True,
    )
    dados = base.read_bytes()
    foto = pasta / "celular.jpg"
    foto.write_bytes(dados[:2] + bloco_exif(orientacao) + dados[2:])
    return foto


def dimensoes(caminho):
    saida = subprocess.run(
        ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(caminho)],
        check=True, capture_output=True, text=True,
    ).stdout
    valores = [int(linha.split()[-1]) for linha in saida.splitlines() if "pixel" in linha]
    return tuple(valores)


class TemExif(unittest.TestCase):
    def test_detecta_exif_de_foto_de_celular(self):
        with tempfile.TemporaryDirectory() as tmp:
            foto = foto_de_celular(Path(tmp), 40, 20, 1)
            self.assertTrue(checar_site.tem_exif(foto))

    def test_ignora_jpeg_sem_exif(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            foto = foto_de_celular(pasta, 40, 20, 1)
            sem = pasta / "sem.jpg"
            sem.write_bytes(sem_app1(foto.read_bytes()))
            self.assertFalse(checar_site.tem_exif(sem))


class PrepararFoto(unittest.TestCase):
    def preparar(self, origem, destino, *extras):
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "preparar_foto.py"), str(origem), str(destino), *extras],
            capture_output=True, text=True,
        )

    def test_remove_localizacao(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            destino = pasta / "pronta.jpg"
            r = self.preparar(foto_de_celular(pasta, 40, 20, 1), destino)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertFalse(checar_site.tem_exif(destino))
            self.assertNotIn(b"Exif", destino.read_bytes())

    def test_aplica_rotacao_do_celular(self):
        # orientação 6 = foto tirada com o celular em pé: precisa girar 90° para ficar em pé
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            destino = pasta / "pronta.jpg"
            r = self.preparar(foto_de_celular(pasta, 40, 20, 6), destino)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(dimensoes(destino), (20, 40))

    def test_reduz_para_a_largura_maxima(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            destino = pasta / "pronta.jpg"
            r = self.preparar(foto_de_celular(pasta, 400, 200, 1), destino, "--maximo", "100")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(dimensoes(destino), (100, 50))
            self.assertIn('width="100" height="50"', r.stdout)


class VideoComLocalizacao(unittest.TestCase):
    def test_detecta_localizacao_de_video_do_iphone(self):
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "v.mov"
            video.write_bytes(b"\x00\x00\x00\x18ftypqt  " + b"com.apple.quicktime.location.ISO6709" + b"+23.5-046.6/")
            self.assertTrue(checar_site.video_com_localizacao(video))

    def test_detecta_atomo_xyz(self):
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "v.mp4"
            video.write_bytes(b"\x00\x00\x00\x18ftypisom" + b"\xa9xyz" + b"+23.5-046.6/")
            self.assertTrue(checar_site.video_com_localizacao(video))

    def test_aceita_video_sem_localizacao(self):
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "v.mp4"
            video.write_bytes(b"\x00\x00\x00\x18ftypisom" + b"\x00" * 64)
            self.assertFalse(checar_site.video_com_localizacao(video))

    def test_ignora_xyz_por_acaso_nos_dados_de_midia(self):
        # No vídeo comprimido (átomo mdat) os bytes ©xyz podem aparecer por acaso (aconteceu em leidy.mp4).
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "v.mp4"
            video.write_bytes(atomo(b"ftyp", b"isom" + b"\x00" * 4) + atomo(b"moov", b"\x00" * 32)
                              + atomo(b"mdat", b"\x13\x37" * 50 + b"\xa9xyz" + b"\x42" * 50))
            self.assertFalse(checar_site.video_com_localizacao(video))

    def test_detecta_xyz_nos_metadados_mesmo_com_dados_de_midia(self):
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "v.mp4"
            video.write_bytes(atomo(b"ftyp", b"isom" + b"\x00" * 4) + atomo(b"mdat", b"\x13\x37" * 50)
                              + atomo(b"moov", atomo(b"udta", atomo(b"\xa9xyz", b"+23.5-046.6/"))))
            self.assertTrue(checar_site.video_com_localizacao(video))


def atomo(tipo, conteudo):
    """Átomo MP4/QuickTime: tamanho (4 bytes), tipo (4 bytes) e conteúdo."""
    return struct.pack(">I", 8 + len(conteudo)) + tipo + conteudo


if __name__ == "__main__":
    unittest.main()
