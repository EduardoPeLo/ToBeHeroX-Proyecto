"""Genera ESQUEMA_DE_RUTAS.md: la historia principal, las decisiones y las rutas a cada final.

Se crea a partir de los datos de story/, así que siempre coincide con el juego.
Uso:  python tools/esquema_rutas.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from story import load_story  # noqa: E402

st = load_story()


def corto(txt, n=38):
    txt = txt.replace('"', "'").replace("*", "")
    return txt if len(txt) <= n else txt[: n - 1] + "…"


# Datos por capítulo
info = {}
for num, ch in st.chapters.items():
    canon_dec = minors = 0
    majors = []
    peleas = []
    for n in ch.nodes.values():
        if n.kind == "fight" and n.canon:
            peleas.append(n.fight.title)
        if not n.opts:
            continue
        if n.canon:
            canon_dec += 1
        for o in n.opts:
            if o.tag == "minor":
                minors += 1
            elif o.tag == "major":
                majors.append((n.id, n.ask or "", o.text, o.ending))
    info[num] = dict(canon=canon_dec, minors=minors, majors=majors, peleas=peleas)

total_dec = sum(1 for n in st.nodes.values() if n.opts)
total_canon = sum(i["canon"] for i in info.values())

out = []
w = out.append
w("# Esquema de rutas")
w("")
w("Proyecto: To Be Hero X: Hilos del Destino (Python).")
w("Equipo: Eduardo Pedroza López y Rogelio Uriel Gutierrez Jimenez.")
w("")
w("Este esquema muestra la **historia principal**, las **decisiones** y las **rutas** que llevan a cada uno de los "
  f"**{len(st.endings)} finales**. Se generó con `python tools/esquema_rutas.py` a partir de los datos del juego.")
w("")
w(f"- Decisiones en total: **{total_dec}** · en la historia principal: **{total_canon}**.")
w("- 🟩 **Canon**: sigue la historia del anime. 🟨 **Menor**: cambia detalles, pero el hilo sigue intacto. "
  "🟥 **Mayor**: rompe el hilo del destino y lleva a un final alternativo.")
w("")

# 1. Diagrama general
w("## 1. Diagrama general")
w("")
w("La columna central es la historia principal. Cada flecha punteada es una decisión mayor (🟥) que saca al jugador del canon. "
  "Al romper el hilo, el capítulo se termina igual (con su versión alterada) y al final se muestra el final alternativo.")
w("")
w("```mermaid")
w("flowchart TD")
w('    INICIO(["Inicio"]) --> C1')
nums = sorted(st.chapters)
for num in nums:
    ch = st.chapters[num]
    i = info[num]
    etiqueta = f"Cap. {num}: {ch.title}<br/>{i['canon']} decisiones canon"
    w(f'    C{num}["{etiqueta}"]')
for a, b in zip(nums, nums[1:]):
    if b == 11:
        w(f'    C{a} -->|"hilo intacto"| C{b}')
    else:
        w(f"    C{a} --> C{b}")
w('    C11 --> E01(["E01: ' + corto(st.endings["E01"].title) + ' (final canónico)"])')
usados = set()
for num in nums:
    for _nid, _ask, txt, end in info[num]["majors"]:
        usados.add(end)
        w(f'    C{num} -.->|"{corto(txt, 30)}"| {end}')
for k in sorted(st.endings):
    if k != "E01":
        w(f'    {k}(["{k}: {corto(st.endings[k].title)}"])')
w("    classDef canon fill:#1f6f3a,color:#fff,stroke:#7ee2a0")
w("    classDef final fill:#7a1f1f,color:#fff,stroke:#ff9b9b")
w("    classDef real fill:#b8860b,color:#000,stroke:#ffd700")
w("    class " + ",".join(f"C{n}" for n in nums) + " canon")
w("    class " + ",".join(k for k in sorted(st.endings) if k != "E01") + " final")
w("    class E01 real")
w("```")
w("")
w("*(GitHub dibuja este diagrama automáticamente. En otro visor se puede pegar el bloque en https://mermaid.live.)*")
w("")

# 2. Historia principal
w("## 2. Historia principal (ruta canónica)")
w("")
w("| Capítulo | Episodios | Decisiones canon | Opciones menores | Peleas del anime |")
w("|---|---|---|---|---|")
for num in nums:
    ch = st.chapters[num]
    i = info[num]
    peleas = ", ".join(i["peleas"]) or "—"
    w(f"| {num}. {ch.title} | {ch.eps} | {i['canon']} | {i['minors']} | {peleas} |")
w("")
w("Si en los capítulos 1-10 solo se eligen opciones canon o menores, el **hilo del destino** sigue intacto, "
  "se desbloquea el capítulo 11 (X) y se llega al final canónico **E01**.")
w("")

# 3. Rutas alternativas
w("## 3. Decisiones que cambian la ruta")
w("")
w("| Capítulo | Pregunta | Decisión (🟥 mayor) | Final |")
w("|---|---|---|---|")
for num in nums:
    for _nid, ask, txt, end in info[num]["majors"]:
        w(f"| {num} | {ask.replace('|', '/')} | {txt.replace('|', '/')} | {end}: {st.endings[end].title} |")
w("")
w("Si en una partida hay varias decisiones mayores, gana el final con más puntos; si empatan, el de la decisión más reciente "
  "(`compute_ending()` en `engine/game.py`).")
w("")

# 4. Lista de finales
w("## 4. Los finales")
w("")
for k in sorted(st.endings):
    e = st.endings[k]
    if k == "E01":
        como = "Seguir el canon (se permiten opciones menores) y terminar el capítulo 11."
    else:
        caps = sorted({num for num in nums for m in info[num]["majors"] if m[3] == k})
        como = (("Decisión mayor en el capítulo " if len(caps) == 1 else "Decisión mayor en los capítulos ") + ", ".join(map(str, caps)) + ".") if caps else \
            "Se obtiene por la combinación de decisiones (ver GUIA_DE_FINALES.md)."
    w(f"- **{k}: {e.title}** — {como}")
w("")

with open(os.path.join(ROOT, "ESQUEMA_DE_RUTAS.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("ESQUEMA_DE_RUTAS.md generado")
