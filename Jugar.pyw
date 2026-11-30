"""Doble clic aquí para jugar (requiere Python con las dependencias de requirements.txt).
La extensión .pyw abre el juego sin mostrar la consola negra."""
import os
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())

from main import main  # noqa: E402

main()
