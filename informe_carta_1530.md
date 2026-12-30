# Cartas de Carlos V al condestable de Castilla, 1530: informe

Biblioteca Nacional de España, Mss/991, ff. 457-461 (21 de abril, Dulcet; también a Luis de Praet) y 548-549 (8 de julio, Augsburgo).

## Estado (2026-12-25)

Imágenes descargadas y comprobadas (`datos/PROCEDENCIA.md`). Las dos cartas están transcritas (v1, un lector): 5.628 signos en
267 líneas; reglas en `analisis/protocolo_transcripcion.md`.

## Lecturas anteriores (buscadas el 2026-12-25)

**No hemos encontrado ninguna lectura anterior.** No quiere decir que no exista.

- **Comprobado:** el *Inventario general de manuscritos* de la BNE, tomo 3, describe las dos cartas como cifradas y no cita ninguna lectura
  (https://archive.org/details/invgenmss03).
- **Comprobado en el mismo inventario:** las cartas del Mss/982 (f. 6) fechadas en Dulcet el 21 de abril son ocho cartas de cortesía y creencia, con la dirección
  en blanco. **Inferido:** no son una copia en claro de la nuestra.
- **Comprobado:** en Cyphersolver (n.º 11983) figura abierta; sus listas (DECODE, Tomokiyo, Lasry) no la recogen.
- **Comprobado:** dos artículos de *Estudios Románicos* 34 (2025) sobre cifras imperiales de 1537-1538 y 1543 no citan el Mss/991, el Mss/982, al Condestable ni a Praet.
- **NO VERIFICADO:**
  - W. Luo, *El lenguaje cifrado de Isabel de Portugal (1530-1539)*, tesis, Universitat de València, 2021, y el libro *Las cifras de Carlos V e Isabel de Portugal con
    los embajadores en Italia (1530-1539)* (https://eusal.es/eusal/catalog/book/978-84-1091-023-2). Reúne 38 claves del Archivo de Simancas. **Es lo primero que hay que
    mirar:** una podría ser la de estas cartas o parecerse.
  - Fernández Álvarez, *Corpus documental de Carlos V*; Galende, «La escritura cifrada durante el reinado de los Reyes Católicos y Carlos V»
    (https://digibug.ugr.es/handle/10481/30410), que no dejó leerse; relación de documentos de 1530 en Cervantes Virtual, tampoco; minutas en Simancas y archivo de
    la casa de Frías.

## Plan

1. Transcribir las dos cartas, con formas base y marcas por separado, y las frases en claro.
2. Sacar la clave con la carta de abril. La de julio queda reservada para comprobarla.
3. Sellar la clave antes de abrir la reserva.

## Primer tanteo: ¿una letra por signo? (2026-12-25, solo con la carta de abril)

Script `analisis/buscar_clave.py` (semilla 20300001). Se busca una tabla «cada signo vale una letra; una letra puede tener varios signos», tomando como nulos `4`, `Lt`, `p=` y `B`.
Puntuación: grupos de cuatro letras del *Quijote*. Era un tanteo, sin predicción sellada.

| Texto | Puntos por grupo de 4 | Resultado |
|:---|:---:|:---|
| Control positivo: castellano cifrado igual, con los mismos huecos | -3,92 | recupera el 98 % de las letras |
| La carta de abril | -3,95 | «ses dee ses eres…»: sin sentido |
| Control negativo: los signos de abril barajados | -4,65 | sin sentido |

- **Comprobado:** el método funciona cuando la cifra es de una letra por signo, y en la carta no da texto.
- **Inferido:** la carta no es una simple sustitución letra a letra. Es probable que mezcle letras con sílabas o palabras enteras (muchos signos llevan una «o» volada,
  como `Lº`, `Aº` o `mº`, que en otras cifras de la época marca una sílaba o una palabra). Falta probarlo.
- La reserva (julio) sigue sin abrir.

## Prueba 2 · ¿letras y sílabas? (2026-12-25, solo con la carta de abril)

Script `analisis/prueba_letras_silabas.py`, semilla 20300002. Dos variantes: «letras» (un signo = una letra, varias por letra) y «sílabas» (un signo = una letra o
una de las 16 parejas de letras más corrientes). Ahora se castiga que las letras salgan con frecuencias impropias del castellano, para evitar el falso «sesese»
de la prueba 1. Medida: qué parte del texto obtenido se cubre con palabras del *Quijote* de 3 letras o más.

**Antes de mirar** (controles hechos, carta sin mirar):

| Variante | Control positivo: cobertura | Aciertos | Control negativo: cobertura |
|:---|:---:|:---:|:---|
| Letras | 0,71 | 99 % de los signos | 0,28 |
| Sílabas | 0,60 | no se puede medir | 0,60 |

- La variante «sílabas» **no sirve**: los signos barajados dan tanta cobertura como el castellano. Con parejas de letras, cualquier cosa parece castellano.
  No se aplica a la carta.
- Variante «letras», predicción: **si la carta es de una letra por signo, su cobertura será de 0,50 o más** (la mitad entre los dos controles) y la tabla tendrá
  sentido. **Lo refuta:** una cobertura por debajo de 0,50.

**Resultado** (carta de abril, variante «letras»): cobertura **0.70**, por encima del 0,50 exigido. Sale castellano corrido. Primeros trozos, sin tocar:
«…cofres con el dinero | los principes han de ser p… | estos en libertad | que se haga asi | secretario… | entregaren a las … guarde en los cofres juntamente con
el dinero | a su cargo … | con las obligaciones que el dicho Aluar[o] de Lugo | el qual ha de ser obligado a recebir | … puesto en los cofres hasta la ribera del agua |
en el batel para pasarlo a Fuente[rr]abia | descargado en la p[a]rte de Fuenterrabia | … la manera que se ha de hazer el ensa[y]e de la moneda | el gran maestre de Francia | los poderes…».
- **Comprobado:** con esa tabla la carta de abril da castellano de 1530 que encaja con las frases en claro (dinero del rescate, cofres, Álvaro de Lugo, Fuenterrabía).
- **Inferido:** la cifra es una sustitución de una letra por signo con varios signos para algunas letras. La prueba 1 falló por un falso óptimo de la búsqueda,
  no porque el sistema fuera otro. `&` = q y `M`/`N` = u explican que `&` vaya siempre ante `M` o `N`.
- **Límite:** la tabla sale de la misma carta en la que se mira. Solo contará cuando funcione en la carta de julio, que sigue sin abrir.

## Prueba 3 · la tabla de abril en la carta de julio (reserva)

Tabla sellada en `analisis/tabla_1530.py` (la de la prueba 2, sin retocar). Script `analisis/prueba_reserva.py`.

**Antes de mirar:** se aplica la tabla tal cual a la carta de julio; los signos que no estén en la tabla se dejan como hueco. Control negativo: los mismos signos de julio
barajados. **Predicción: cobertura de 0,50 o más en julio, y el control barajado por debajo de 0,35. Lo refuta:** julio por debajo de 0,50.

**Resultado:** cobertura en julio **0,61** (hacía falta 0,50); con los signos barajados, **0,16**. **Predicción cumplida.** De 2.298 signos de julio, 83 no tienen valor en la tabla.
El texto sale corrido, sin retocar nada: «que el trueque se hiziese en el arenal de la parte de Fuente[rrabía]… en medio de la canal… teniades concertado que la entrega
se oviese de hazer… por nuestra parte no aya falta… al dicho musiur de Prat… el buen efeto de ese negocio…».
- **Comprobado:** la tabla sacada solo de abril lee la carta de julio, que no se había usado. Es la clave de las dos cartas.
- **Inferido:** en julio la «c» falta casi siempre («prin_ipes», «_omo»): algún signo de julio que no aparece en abril (seguramente `u`) vale «c». Es edición, no cambia la prueba.
- **Límite:** quedan por fijar los signos raros, los supuestos nulos y la división en palabras. Falta la revisión de una persona experta.

## Lectura comentada (2026-12-25)

Escrita en `lectura_carta_1530.md` (español) y `lectura_carta_1530.en.md` (inglés), con la tabla de edición v2 (`analisis/edicion_1530.py`; salida literal en
`resultados/edicion_v2_abril.txt` y `..._julio.txt`). La tabla sellada no se ha tocado.

Cambios de edición sobre la tabla sellada, cada uno con su motivo en el script:

| Signo | Sellada | Edición | Motivo | Grado |
|:---:|:---:|:---:|:---|:---:|
| `D` | a | y | «_ joyas», «_ que», «a_a» = aya | probable |
| `E` | d | z | «ha_er», «hi_iese» | probable |
| `u` | sin valor | c | «prin_ipes», «re_ebimiento» (solo en julio) | probable |
| `Q` | sin valor | r | «_ecebir», «fuente_abia» | probable |
| `J`, `G` | sin valor | s | «francese_», «co_as» | probable |
| `S` | sin valor | ñ | «se_alo», «se_aladas» | probable |
| `Ln` | sin valor | x | «e_presamente», «de_eis», «venta_a» | probable |
| `6t` | sin valor | d | «calida_» | dudoso |
| `ben` | sin valor | el rey de Francia | palabra entera, por el sentido | conjetura |
| `en` | sin valor | la emperatriz | palabra entera, por el sentido | conjetura |
| `GT` | sin valor | — | parece una fecha; sin leer | sin leer |

- **Comprobado:** con la tabla v2 las dos cartas se leen de corrido, salvo media docena de huecos marcados.
- **Inferido:** abril trata del dinero del rescate, el ensaye, las prórrogas, la espera de los príncipes y la gente de Bayona; julio, del lugar del canje (arenal o
  canal del Bidasoa) y de los avisos de gente de guerra en la frontera.
- Publicado en GitHub el 2026-12-25 (https://github.com/coforfe/cartas-carlosv-1530). Falta la revisión por una persona experta.

## Lectura revisada (2026-12-26)

Al preparar los avisos se cotejó la lectura con la salida literal de la clave, letra a letra, y los sitios dudosos se miraron en las fotos. Tabla nueva en `analisis/edicion_1530_v3.py`;
salida en `resultados/edicion_v3_abril.txt` y `resultados/edicion_v3_julio.txt`. La v2, la tabla sellada y las pruebas quedan como estaban.

- **Comprobado:** `mp` = ll (17 de 17: «ellas», «dello», «allí», «llegado», «aquella», «villa») y `Q` = rr (10 de 10: «rrecebir», «Fuenterrabía», «correo», «guerra»). La tabla sellada
  solo admitía una letra por signo.
- **Corregido:** faltaba en abril la frase en claro «y todo lo demás es fácil» (ff. 458v, l. 19-20); «p[e]ro que toda[v]ía os escriviría», no «Pro[me]tió»; «ni venga aí», no «acá»; «haziéndogelo»; «y vos y musior de Prat».
- **Inferido:** «des[a] villa y San Sebastián» (f. 549v): la villa sería Fuenterrabía, porque el f. 460v dice en claro «fortificar a Sant Sebastian y Fuente Rabía».
- La primera lectura normalizaba la ortografía sin decirlo y completaba letras sin marcarlas. Ahora se declara y se marca.
- **Límite:** lo ha revisado el mismo lector, que ya conocía la lectura.

## Prueba 4 · los signos que corta el pliegue, por la forma (2026-12-30, carta de abril)

- **Scripts:** `analisis/cortados_abril.py`, `analisis/cortados_abril_plantilla.html`, `analisis/cortados_abril_cuenta.py`. Semilla: 20300004.
- **Regla, escrita antes (commit 4fdbf4b):** `resultados/cortados_abril_regla.md`. Una persona que no conoce la clave elige en una cartilla de 31 signos. Vale si acierta 8 de los 10 controles.
- **Resultados:** `resultados/cortados_abril_persona.txt`, `cortados_abril_lector_a.txt`, `cortados_abril_solucion.json`, `cortados_abril_cuenta.txt`.

**Resultado: no vale.** La persona acertó 3 de los 10 controles; en otros 5 respondió que no se veía lo suficiente. En los sitios coincidió con la lectura en 6 de 21, que no se cuentan. Un lector automático, que no decide, acertó 7 de 10 controles y 13 de 21 sitios: tampoco llega. **Ningún hueco cambia.** El recuento sigue igual.

**Límite.** Los controles son signos enteros a los que se dejó a la vista la mitad: puede que fuera una prueba demasiado dura para una foto con tan poco detalle. No se repite con una regla más blanda, porque los sitios ya están vistos. Lo que hace falta son fotos con más detalle y el tomo más abierto.

## Página de GitHub (2026-12-25)

Publicada el 2026-12-25: README en inglés y en español, tres figuras recortadas de las fotos de la BNE, la clave generada desde la tabla de edición y las licencias
(MIT para el código, CC BY 4.0 para lo demás). **Comprobado:** al repetir las pruebas 2 y 3 salen los mismos archivos, sin un byte de diferencia; huellas en `resultados/SHA256SUMS`.
