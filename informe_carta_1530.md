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
