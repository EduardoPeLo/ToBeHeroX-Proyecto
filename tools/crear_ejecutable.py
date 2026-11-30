"""Crea el ejecutable de Windows (ToBeHeroX.exe) con PyInstaller.

Uso:  python -m pip install pyinstaller
      python tools/crear_ejecutable.py

Resultado:
    dist/ToBeHeroX/ToBeHeroX.exe   <- el juego (abrir este archivo)
    dist/ToBeHeroX.zip             <- la misma carpeta comprimida, para compartir o subir a GitHub Releases
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "ToBeHeroX"


def make_icon(path):
    """Icono del .exe a partir del retrato de X (si existe)."""
    src = os.path.join(ROOT, "assets", "personajes", "x.png")
    try:
        from PIL import Image
        img = Image.open(src).convert("RGBA")
        side = min(img.size)
        img = img.crop(((img.width - side) // 2, 0, (img.width + side) // 2, side))
        img.save(path, sizes=[(256, 256), (64, 64), (32, 32), (16, 16)])
        return path
    except Exception:  # noqa: BLE001 - sin icono si no hay Pillow o imagen
        return None


def main():
    os.chdir(ROOT)
    build = os.path.join(ROOT, "build")
    dist = os.path.join(ROOT, "dist")
    os.makedirs(build, exist_ok=True)
    icon = make_icon(os.path.join(build, "icono.ico"))
    cmd = [sys.executable, "-m", "PyInstaller", "main.py", "--name", NAME, "--noconfirm", "--clean",
           "--windowed", "--onedir", "--distpath", dist, "--workpath", build, "--specpath", build,
           "--collect-submodules", "story", "--collect-submodules", "engine",
           "--hidden-import", "webview", "--hidden-import", "cv2"]
    if icon:
        cmd += ["--icon", icon]
    print(">", " ".join(cmd))
    subprocess.check_call(cmd)
    out = os.path.join(dist, NAME)
    # Las imágenes van junto al .exe (no dentro), para poder cambiarlas sin recompilar.
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(out, "assets"), dirs_exist_ok=True)
    shutil.copy(os.path.join(ROOT, "README.md"), out)
    archive = shutil.make_archive(os.path.join(dist, NAME), "zip", dist, NAME)
    print(f"\nListo:\n  {os.path.join(out, NAME + '.exe')}\n  {archive}")


if __name__ == "__main__":
    main()
