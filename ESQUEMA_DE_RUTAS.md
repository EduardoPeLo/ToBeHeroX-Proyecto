# Esquema de rutas

Proyecto: To Be Hero X: Hilos del Destino (Python).
Equipo: Eduardo Pedroza López y Rogelio Uriel Gutierrez Jimenez.

Este esquema muestra la **historia principal**, las **decisiones** y las **rutas** que llevan a cada uno de los **14 finales**. Se generó con `python tools/esquema_rutas.py` a partir de los datos del juego.

- Decisiones en total: **341** · en la historia principal: **175**.
- 🟩 **Canon**: sigue la historia del anime. 🟨 **Menor**: cambia detalles, pero el hilo sigue intacto. 🟥 **Mayor**: rompe el hilo del destino y lleva a un final alternativo.

## 1. Diagrama general

La columna central es la historia principal. Cada flecha punteada es una decisión mayor (🟥) que saca al jugador del canon. Al romper el hilo, el capítulo se termina igual (con su versión alterada) y al final se muestra el final alternativo.

```mermaid
flowchart TD
    INICIO(["Inicio"]) --> C1
    C1["Cap. 1: Nice<br/>18 decisiones canon"]
    C2["Cap. 2: E-Soul<br/>18 decisiones canon"]
    C3["Cap. 3: Lucky Cyan<br/>17 decisiones canon"]
    C4["Cap. 4: Queen<br/>16 decisiones canon"]
    C5["Cap. 5: Loli<br/>16 decisiones canon"]
    C6["Cap. 6: Ghostblade<br/>16 decisiones canon"]
    C7["Cap. 7: Los Johnnies<br/>16 decisiones canon"]
    C8["Cap. 8: El Incidente de las Ruinas<br/>16 decisiones canon"]
    C9["Cap. 9: Dragon Boy<br/>16 decisiones canon"]
    C10["Cap. 10: Ahu<br/>16 decisiones canon"]
    C11["Cap. 11: X<br/>10 decisiones canon"]
    C1 --> C2
    C2 --> C3
    C3 --> C4
    C4 --> C5
    C5 --> C6
    C6 --> C7
    C7 --> C8
    C8 --> C9
    C9 --> C10
    C10 -->|"hilo intacto"| C11
    C11 --> E01(["E01: X (final canónico)"])
    C1 -.->|"Salir corriendo para contárse…"| E02
    C1 -.->|"Usar toda su confianza para l…"| E03
    C2 -.->|"Contener la rabia y seguir el…"| E04
    C2 -.->|"Ofrecerse a Rock como su arma…"| E05
    C3 -.->|"No irse sin él: volver a busc…"| E09
    C3 -.->|"Abrazar el culto: anunciar qu…"| E06
    C4 -.->|"Porque sospecha que su padre …"| E07
    C4 -.->|"Tocar el miedo de Bowa para r…"| E06
    C5 -.->|"Que el mundo debe saberlo YA:…"| E08
    C5 -.->|"'Tienes razón... y tú tampoco…"| E09
    C6 -.->|"Romper su placa de Mighty Glo…"| E09
    C6 -.->|"Dejar que el miedo lo llene"| E06
    C7 -.->|"Dejar que Big Johnny destroce…"| E14
    C7 -.->|"Dejarlo volver a su origen, a…"| E09
    C8 -.->|"Desobedecer a Shand y decirle…"| E02
    C8 -.->|"Dejar de llamarlo: que lo des…"| E06
    C9 -.->|"Tirar la jeringa al mar y adv…"| E10
    C9 -.->|"Quedarte. Prometiste no inter…"| E05
    C10 -.->|"De alguna forma, hacer entend…"| E11
    C10 -.->|"Revelar a la Comisión quién e…"| E12
    C11 -.->|"Cumplir la orden de la Comisi…"| E12
    C11 -.->|"Suplicarle que desaparezca pa…"| E13
    E02(["E02: Sin Máscara"])
    E03(["E03: Claro de Luna"])
    E04(["E04: Relámpago sin Dueño"])
    E05(["E05: El Trono de Cero"])
    E06(["E06: La Era del Miedo"])
    E07(["E07: La Verdad de la Reina"])
    E08(["E08: Un Mundo sin Confianza"])
    E09(["E09: Lo que de Verdad Importa"])
    E10(["E10: La Sonrisa que Siguió"])
    E11(["E11: Solo un Perro"])
    E12(["E12: La Caída de X"])
    E13(["E13: Un Oficinista Cualquiera"])
    E14(["E14: Llama Apagada"])
    classDef canon fill:#1f6f3a,color:#fff,stroke:#7ee2a0
    classDef final fill:#7a1f1f,color:#fff,stroke:#ff9b9b
    classDef real fill:#b8860b,color:#000,stroke:#ffd700
    class C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11 canon
    class E02,E03,E04,E05,E06,E07,E08,E09,E10,E11,E12,E13,E14 final
    class E01 real
```

*(GitHub dibuja este diagrama automáticamente. En otro visor se puede pegar el bloque en https://mermaid.live.)*

## 2. Historia principal (ruta canónica)

| Capítulo | Episodios | Decisiones canon | Opciones menores | Peleas del anime |
|---|---|---|---|---|
| 1. Nice | Episodios 1-4 | 18 | 59 | Nice contra el ex-jefe, Nice contra Wreck, Nice contra la estatua de Firm-Man, El Hombre Común contra God Eye |
| 2. E-Soul | Episodios 5-7 | 18 | 56 | Yang Cheng contra los secuestradores, E-Soul contra E-Soul |
| 3. Lucky Cyan | Episodios 8-10 | 17 | 58 | Lucky Cyan contra el director, Lucky Cyan contra Luo |
| 4. Queen | Episodios 11-12 | 16 | 54 | Queen y Bowa contra el desconocido, Queen contra Bowa |
| 5. Loli | Episodios 13-14 | 16 | 54 | Loli y Nuonuo contra DJ Shindig |
| 6. Ghostblade | Episodios 15-16 | 16 | 56 | Ghostblade contra DJ Shindig |
| 7. Los Johnnies | Episodios 17-18 | 16 | 54 | Big Johnny contra Vortex |
| 8. El Incidente de las Ruinas | Episodios 19-20 | 16 | 59 | E-Soul contra Ghostblade y Little Johnny, Loli contra Nice, Loli contra los clones del miedo, Queen contra todos |
| 9. Dragon Boy | Episodios 21-22 | 16 | 63 | Smile contra Dragon Boy, Dragon Boy contra Smile berserk, Nice contra Dragon Boy, X contra Dragon Boy |
| 10. Ahu | Episodio 23 | 16 | 64 | X contra los clones, Ahu contra el clon |
| 11. X | Episodio 24 | 10 | 32 | X contra la Comisión |

Si en los capítulos 1-10 solo se eligen opciones canon o menores, el **hilo del destino** sigue intacto, se desbloquea el capítulo 11 (X) y se llega al final canónico **E01**.

## 3. Decisiones que cambian la ruta

| Capítulo | Pregunta | Decisión (🟥 mayor) | Final |
|---|---|---|---|
| 1 | Miss J, la representante de Nice, lo acorrala. ¿Cómo reacciona Lin Ling? | Salir corriendo para contárselo a la prensa | E02: Sin Máscara |
| 1 | E-Soul levanta la mano hacia Moon. ¿Qué hace Lin Ling? | Usar toda su confianza para lanzarse entre Moon y el relámpago | E03: Claro de Luna |
| 2 | Shang Chao muere en sus brazos. ¿Qué hace Yang Cheng? | Contener la rabia y seguir el rastro del asesino | E04: Relámpago sin Dueño |
| 2 | ¿Acepta la estrategia de Rock? | Ofrecerse a Rock como su arma, para cualquier cosa | E05: El Trono de Cero |
| 3 | Luo se queda atrás para que ella escape. ¿Qué hace Cyan? | No irse sin él: volver a buscarlo | E09: Lo que de Verdad Importa |
| 3 | La opinión pública se vuelve contra ella. ¿Qué hace Cyan? | Abrazar el culto: anunciar que ella es su diosa | E06: La Era del Miedo |
| 4 | ¿Por qué quiere esa caja negra? | Porque sospecha que su padre y DOS ocultan algo | E07: La Verdad de la Reina |
| 4 | ¿Qué hace Queen con Bowa? | Tocar el miedo de Bowa para recuperar fuerzas | E06: La Era del Miedo |
| 5 | ¿Qué piensa Loli del secreto? | Que el mundo debe saberlo YA: publicarlo todo | E08: Un Mundo sin Confianza |
| 5 | ¿Qué responde Loli? | 'Tienes razón... y tú tampoco deberías ir' | E09: Lo que de Verdad Importa |
| 6 | ¿Qué elige? | Romper su placa de Mighty Glory delante de ella | E09: Lo que de Verdad Importa |
| 6 | El miedo intenta entrar. ¿Qué hace? | Dejar que el miedo lo llene | E06: La Era del Miedo |
| 7 | ¿Qué hace Little Johnny? | Dejar que Big Johnny destroce a Vortex | E14: Llama Apagada |
| 7 | ¿Qué hace Little Johnny? | Dejarlo volver a su origen, aunque abandonen FOMO | E09: Lo que de Verdad Importa |
| 8 | Nice tiene delante a Nuonuo, aterrorizada. ¿Qué hace? | Desobedecer a Shand y decirle que huya | E02: Sin Máscara |
| 8 | Big Johnny se descontrola. ¿Qué hace Little Johnny? | Dejar de llamarlo: que lo destruya todo | E06: La Era del Miedo |
| 9 | Nice tiene la jeringa en la mano. ¿Qué hace? | Tirar la jeringa al mar y advertir a Smile | E10: La Sonrisa que Siguió |
| 9 | ¿Qué haces? | Quedarte. Prometiste no intervenir | E05: El Trono de Cero |
| 10 | ¿Qué hace Ahu? | De alguna forma, hacer entender que no fue él | E11: Solo un Perro |
| 10 | Ahu ha descubierto quién es X. ¿Qué hace? | Revelar a la Comisión quién es X | E12: La Caída de X |
| 11 | ¿Cómo intenta convencerlo Ahu? | Cumplir la orden de la Comisión y atacarlo | E12: La Caída de X |
| 11 | ¿Qué hace Ahu? | Suplicarle que desaparezca para siempre | E13: Un Oficinista Cualquiera |

Si en una partida hay varias decisiones mayores, gana el final con más puntos; si empatan, el de la decisión más reciente (`compute_ending()` en `engine/game.py`).

## 4. Los finales

- **E01: X** — Seguir el canon (se permiten opciones menores) y terminar el capítulo 11.
- **E02: Sin Máscara** — Decisión mayor en los capítulos 1, 8.
- **E03: Claro de Luna** — Decisión mayor en el capítulo 1.
- **E04: Relámpago sin Dueño** — Decisión mayor en el capítulo 2.
- **E05: El Trono de Cero** — Decisión mayor en los capítulos 2, 9.
- **E06: La Era del Miedo** — Decisión mayor en los capítulos 3, 4, 6, 8.
- **E07: La Verdad de la Reina** — Decisión mayor en el capítulo 4.
- **E08: Un Mundo sin Confianza** — Decisión mayor en el capítulo 5.
- **E09: Lo que de Verdad Importa** — Decisión mayor en los capítulos 3, 5, 6, 7.
- **E10: La Sonrisa que Siguió** — Decisión mayor en el capítulo 9.
- **E11: Solo un Perro** — Decisión mayor en el capítulo 10.
- **E12: La Caída de X** — Decisión mayor en los capítulos 10, 11.
- **E13: Un Oficinista Cualquiera** — Decisión mayor en el capítulo 11.
- **E14: Llama Apagada** — Decisión mayor en el capítulo 7.
