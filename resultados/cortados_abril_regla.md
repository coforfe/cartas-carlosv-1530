# Signos cortados de la carta de abril: regla escrita antes de la prueba (2026-12-30)

**Pregunta.** Muchos finales de renglón de los vueltos se dieron por perdidos y en la foto se ve parte del signo. ¿Se puede decir cuál es, solo por la forma?

**Quién.** Una persona que no conoce la clave ni consulta la lectura. Hace la prueba una vez.

**Cómo.** `analisis/cortados_abril.py` (semilla 20300004) prepara 31 recortes en orden sorteado: 21 sitios y 10 controles. Para cada uno se elige un signo entero de una cartilla de 31, o «no se ve lo suficiente». Los controles son signos enteros y seguros de la misma carta, tapados como si los cortara el pliegue.

**Regla.**
- La prueba vale si acierta al menos 8 de los 10 controles. Si no, no se usa nada de ella.
- Un sitio pasa a leído si la persona elige el signo que pide la lectura, u otro que valga la misma letra (última columna). Si elige otro, o «no se ve», sigue como hueco.
- «s[on]» necesita los dos signos.
- Al azar se acertaría un sitio con probabilidad de 1 a 3 entre 31.
- Un lector automático que tampoco conoce la clave hace la misma prueba. Su resultado se publica, pero no decide.
- La copia `transcripcion_v1_abril.txt` y la tabla sellada no cambian. El resultado va en archivo aparte.

**Límite, dicho antes.** Los sitios los eligió quien conoce la clave, mirando dónde queda tinta. Los signos raros (`Q`, `G`, `Z`, `B`, `b`, `p=`) no están en la cartilla.

**Sitios** (quien haga la prueba no debe leer esta tabla antes).

| Sitio | Palabra incompleta | Signos que valen |
|:-:|:-:|:-:|
| 457v.07 | se [han] | `e` |
| 457v.27 | Alvar[o] | `#` `H` `0` |
| 458r.08 | Á[l]varo | `q` |
| 458r.13 | jo[y]as | `D` |
| 458r.23 | diferenc[i]a | `m` `P` |
| 458v.08 | [v]isto | `M` `N` |
| 458v.11 | emba[j]ador | `Ln` |
| 458v.12 | es[to] (sería «eso») | `H` `#` `0` |
| 458v.20 | d[e]seo | `x` |
| 458v.21 | nuestr[a] | `e` `p` |
| 458v.23 | [p]or | `F` |
| 458v.26 | toda[v]ía | `M` `N` |
| 459r.02 | servi[c]io | `8` |
| 459v.21 | q[u]itar | `M` `N` |
| 459v.22 | e[l] | `q` |
| 459v.23 | l[a] | `e` `p` |
| 459v.32 | [a]partar | `e` `p` |
| 460v.12 | s[e] | `x` |
| 460v.15a | s[on], primer signo | `0` `#` `H` |
| 460v.15b | s[on], segundo signo | `L` |
| 460v.16 | [p]or | `F` |
