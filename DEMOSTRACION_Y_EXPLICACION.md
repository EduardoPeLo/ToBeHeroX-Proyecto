# Demostración de rutas y explicación técnica

Proyecto: To Be Hero X: Hilos del Destino (Python).
Equipo: Eduardo Pedroza López y Rogelio Uriel Gutierrez Jimenez.

## 1. Demostración de rutas

Las cinco rutas se jugaron completas con el motor del juego. Cada una se puede repetir en el juego tomando las decisiones indicadas; en todas las demás decisiones se eligió la opción canónica.

| Ruta | Decisión que se tomó | Final obtenido | Decisiones tomadas |
|---|---|---|---|
| A. Historia original | Siempre la opción canónica (verde) | E01 "X" (final canónico, se abre el capítulo 11) | 175 |
| B. Desviaciones menores | Cap. 1: "Dar un paso atrás y respirar hondo"; Cap. 2: "Aceptar y confesarle que le gusta"; Cap. 4: "Felicitándola de verdad" (opciones amarillas) | E01 "X": las decisiones menores no rompen el canon | 175 |
| C. Salvar a Moon | Cap. 1, ¿qué hace Lin Ling cuando E-Soul ataca a Moon?: "Usar toda su confianza para lanzarse entre Moon y el relámpago" (roja) | E03 "Claro de Luna" (el capítulo 11 queda sellado) | 172 |
| D. Smile sobrevive | Cap. 9, Nice con la jeringa: "Tirar la jeringa al mar y advertir a Smile" (roja) | E10 "La Sonrisa que Siguió" | 156 |
| E. Ahu no miente | Cap. 10: "De alguna forma, hacer entender que no fue él" (roja) | E11 "Solo un Perro" | 168 |

Cómo comprobarlo:

- `python tools/validar.py` cuenta las decisiones (341 en total, 175 de la historia original) y juega 20 000 partidas al azar. Confirma que se llega a los 14 finales.
- `python main.py --consola --pistas` permite jugar las rutas en modo texto, viendo qué opción es canon.
- `GUIA_DE_FINALES.md` lista qué decisión lleva a cada uno de los 14 finales.

## 2. Explicación técnica

El juego está dividido en tres partes:

- `story/`: los datos de la historia (11 capítulos y 14 finales).
- `engine/game.py`: la lógica del juego (estado, decisiones, finales y guardado).
- `engine/ui.py`: la interfaz gráfica con pygame. `jugar_consola.py` es la versión en texto.

Cada escena es un nodo con texto y opciones. Cada opción indica a qué nodo lleva y qué variables cambia.

### Variables de estado
- `class State` (`engine/game.py`, línea 24) guarda el avance de la partida:
  - `flags`: decisiones importantes tomadas, por ejemplo `moon_viva`.
  - `vars`: relaciones con personajes, por ejemplo `rel_moon`.
  - `majors`: decisiones que rompen el canon.
  - `chapter`, `done` y `decisions`: capítulo actual, capítulos completados y número de decisiones.
- Estas variables se usan más adelante: el texto cambia según `rel_moon`, el capítulo 11 solo se abre si `majors` está vacía y el final se elige con `majors`.

### Condicionales (if / elif / else)
- `choose()`, `engine/game.py` línea 123: `if opt.tag == "canon"` / `elif "minor"` / `elif "major"` decide qué contador aumenta.
- `finish_chapter()`, línea 143: decide si se pasa al siguiente capítulo, si se desbloquea X o si se muestra un final.

### Selección múltiple
- `match-case` en `pedir_opcion()` (`jugar_consola.py`, línea 70): gestiona las respuestas del menú (salir, ayuda, número válido, número fuera de rango, texto).
- `elif` encadenado en el menú de ajustes (`engine/ui.py`, línea 1078).

### Funciones
- `engine/game.py`: `choose`, `advance`, `finish_chapter`, `compute_ending`, `save_game`, `load_game`.
- `engine/model.py`: `compile_cond`, `parse_text`, `C`, `M`, `X`.
- `engine/ui.py`: `title_screen`, `chapter_select`, `scene_screen`, `fight_screen`, `ending_screen`, entre otras.

### Ciclos (while / for)
- `while True` en `pedir_opcion()` (`jugar_consola.py`, línea 65): repite la pregunta hasta que el dato sea válido.
- `while self.running` en cada pantalla de `engine/ui.py`: es el ciclo de juego que dibuja y lee el teclado y el ratón.
- `for` en `compute_ending()` (`engine/game.py`, línea 172): recorre las decisiones mayores para elegir el final.
- `for` en `tools/validar.py`: juega 20 000 partidas de prueba.

### Validación de datos
- Versión de texto, `pedir_opcion()` en `jugar_consola.py`. Si se escribe una letra o un número fuera de rango, el programa no falla: muestra "Opción inválida…" y vuelve a pedir el dato.
- Versión gráfica, `engine/ui.py` línea 780. Las teclas que no corresponden a una opción se ignoran y se muestra el aviso "Opción inválida: elige del 1 al N".

### Estructuras de datos
- **Diccionarios**: los nodos de cada capítulo (`Chapter.nodes`), los finales (`ENDINGS`) y los videos (`story/medios.py`).
- **Listas**: las opciones de cada decisión y el historial de decisiones (`State.log`).
- **Clases** (`dataclass`): `State`, `Node`, `Option` y `Fight`.
- **Archivos JSON**: el guardado de partidas en `saves/partidaN.json`.
