# Dos cartas cifradas de Carlos V, 1530: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1530).

> **Estado: la clave está encontrada y comprobada, y las dos cartas se leen de corrido.** La clave se sacó solo de la carta de abril y se comprobó en la de julio, que se había guardado aparte sin mirar. Quedan algunos signos dudosos y una fecha sin leer. Falta que lo revise una persona experta. [Aquí está la lectura](lectura_carta_1530.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-las-cartas-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 26 de diciembre de 2026, tras la prueba 3 y la lectura comentada.*

En 1530 Carlos V escribió desde Dulcet (21 de abril) y desde Augsburgo (8 de julio) dos cartas a Pedro Fernández de Velasco, condestable de Castilla; la primera va también a Luis de Praet. Tratan de la entrega de los hijos de Francisco I de Francia, rehenes en Castilla, a cambio de su rescate. Una parte va en castellano corriente y otra en cifra. Se conservan en la Biblioteca Nacional de España (Mss/991, ff. 457-461 y 548-549). Hemos buscado lecturas anteriores y no hemos encontrado ninguna, sin agotar la búsqueda; no se ha mirado en archivos.

Este es un estudio histórico y lingüístico de documentos de hace casi 500 años. «Cifra», «clave» y «descifrar» se refieren solo a esos textos del siglo XVI.

![Página de la carta de abril: tres líneas en castellano y, debajo, dos líneas de letras y signos dentro de recuadros rojos](docs/img/de_claro_a_cifra.jpg)

*Folio 457v. La carta habla en claro de «las joyas y prendas, y las escripturas» que ha de entregar el rey de Francia, y sigue en cifra. Los recuadros marcan dos líneas cifradas: «… se [h]an de recebir en Bayona», «y ponerse en los», «cofres con el dinero». Foto: Biblioteca Nacional de España, Mss/991, CC BY 4.0; recortada y con los recuadros añadidos.*

### Lo que sabemos

- **De qué tratan.** Abril: cómo recibir, guardar y pasar en barca a Fuenterrabía el dinero del rescate; el ensaye de la moneda; las prórrogas; dónde esperan los príncipes; la gente de guerra en Bayona. Julio: si el canje se hace en el arenal de Fuenterrabía o en medio del río Bidasoa, y los avisos de tropas en la frontera.
- **El sistema es sencillo:** cada signo vale una letra (dos de ellos, las dobles «ll» y «rr»), y las letras más frecuentes tienen dos o tres signos. Hay además unos pocos signos nulos y, en julio, dos signos que parecen valer una palabra entera.
- **La clave funciona en texto que no se usó para hacerla.** Sacada solo de la carta de abril y sellada antes de mirar la de julio, en julio cubre con palabras castellanas el 61 % del texto. Se pedía el 50 %; con los signos barajados, el 16 % (prueba 3).
- **Las dos cartas usan los mismos signos.** De 44 signos distintos en julio, solo ocho, todos raros, no salen en abril.
- **La lectura encaja con lo que la carta dice en claro:** Álvaro de Lugo, los cofres, la barca, Fuenterrabía, el duque y el delfín.

### Lo que no sabemos

- **Algunos signos** tienen un valor dudoso o deducido solo por el sentido, marcados con «(?)» o entre corchetes. Una fecha sigue sin leer.
- **Lo que tapa el margen interior.** Algunas líneas pierden una letra al final; lo que ponemos entre [ ] es nuestro. Hemos probado a reconocer por la forma los signos cortados y no se puede con estas fotos (prueba 4).
- **Cuánto falla la transcripción.** La hizo y la repasó el mismo lector, un modelo de Claude.

Es un proyecto hermano de las cartas de Londres de [1687](https://github.com/coforfe/carta-londres-1687) y [1624](https://github.com/coforfe/carta-londres-1624), la de [París de 1575](https://github.com/coforfe/carta-paris-1575), las [pruebas del manuscrito Voynich](https://github.com/coforfe/voynich-decipherment-tests) y el [Libro Mudo del Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte).

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Francisco I de Francia cayó preso en la batalla de Pavía, en 1525. Para volver a su reino dejó en Castilla, como rehenes, a sus dos hijos mayores. La paz de Cambrai, en 1529, fijó el rescate en dos millones de escudos.

**Qué preocupaba.** Que Francia pagara todo y en buena moneda, que nadie diera un golpe de mano durante el canje y que un retraso no rompiera la paz. El Emperador llega a discutir si el cambio se hace en el arenal de Fuenterrabía o en medio del río. Se hizo el 1 de julio, y la segunda carta, del día 8, se escribió sin saberlo.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_(1500%E2%80%931558),_formerly_attributed_to_Titian_(Alte_Pinakothek,_Munich).jpg"><img src="docs/img/retratos/1530_carlos_v.jpg" width="110" alt="Retrato de Carlos V"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Carlos_I_de_Espa%C3%B1a">Carlos V</a></b><br>escribe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fran%C3%A7ois_III_de_Bretagne_-_Dauphin_de_France.jpg"><img src="docs/img/retratos/1530_delfin_francisco.jpg" width="110" alt="Retrato de Francisco, el delfín"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Francisco_III_de_Breta%C3%B1a">Francisco, el delfín</a></b><br>rehén</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Henry_II_of_France-Fran%C3%A7ois_Clouet_(altered).jpg"><img src="docs/img/retratos/1530_enrique_ii.jpg" width="110" alt="Retrato de Enrique, futuro Enrique II"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Enrique_II_de_Francia">Enrique, futuro Enrique II</a></b><br>rehén; aquí, ya rey</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Joos_van_Cleve_003.jpg"><img src="docs/img/retratos/1530_leonor_de_austria.jpg" width="110" alt="Retrato de Leonor de Austria"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Leonor_de_Austria">Leonor de Austria</a></b><br>reina de Francia</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Corneille_de_Lyon_-_Portrait_of_Anne_de_Montmorency.jpg"><img src="docs/img/retratos/1530_anne_de_montmorency.jpg" width="110" alt="Retrato de Anne de Montmorency"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Anne_de_Montmorency">Anne de Montmorency</a></b><br>gran maestre de Francia</sub></td>
</tr>
</table>

- *Escribe:* **[Carlos V](https://es.wikipedia.org/wiki/Carlos_I_de_Espa%C3%B1a)**, emperador y rey de España, de viaje por Italia y Alemania.
- *Recibe:* **[Pedro Fernández de Velasco](https://es.wikipedia.org/wiki/Pedro_Fern%C3%A1ndez_de_Velasco_y_Tovar)**, condestable de Castilla, encargado de guardar y entregar a los príncipes. La primera carta va también a **[Luis de Praet](https://es.wikipedia.org/wiki/Luis_de_Praet)**, consejero flamenco del Emperador.
- *Se menciona a:* los príncipes **[Francisco](https://es.wikipedia.org/wiki/Francisco_III_de_Breta%C3%B1a)**, el delfín, y **[Enrique](https://es.wikipedia.org/wiki/Enrique_II_de_Francia)**, futuro Enrique II; **[Leonor de Austria](https://es.wikipedia.org/wiki/Leonor_de_Austria)**, hermana del Emperador y nueva reina de Francia; **[Anne de Montmorency](https://es.wikipedia.org/wiki/Anne_de_Montmorency)**, gran maestre de Francia; **Álvaro de Lugo**, que recibe el dinero; y el **[conde de Alcaudete](https://es.wikipedia.org/wiki/Mart%C3%ADn_Alonso_Fern%C3%A1ndez_de_C%C3%B3rdoba_Montemayor_y_Velasco)**, que vigila la frontera desde Pamplona.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Carlos V:** atribuido a Tiziano, 1548. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_%281500%E2%80%931558%29,_formerly_attributed_to_Titian_%28Alte_Pinakothek,_Munich%29.jpg)
- **Francisco, el delfín:** a la manera de Corneille de Lyon, siglo XVI. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fran%C3%A7ois_III_de_Bretagne_-_Dauphin_de_France.jpg)
- **Enrique, futuro Enrique II:** taller de François Clouet, 1559. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Henry_II_of_France-Fran%C3%A7ois_Clouet_%28altered%29.jpg)
- **Leonor de Austria:** Joos van Cleve, hacia 1530. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Joos_van_Cleve_003.jpg)
- **Anne de Montmorency:** Corneille de Lyon, hacia 1533-1536. [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Corneille_de_Lyon_-_Portrait_of_Anne_de_Montmorency.jpg)

</details>

<!-- /contexto -->

## Qué dicen las cartas, en español y en inglés

Algunos pasajes de lo cifrado. La puntuación, los acentos, las mayúsculas y parte de la ortografía (h, b y v, n o m ante p y b) son nuestros. «[ ]» es lo completado por el sentido; «(?)», lo dudoso. Lectura de un modelo de Claude, sin revisión experta. Texto completo, con lo que va en claro: [lectura en español](lectura_carta_1530.md) · [en inglés](lectura_carta_1530.en.md).

| Carta | Español | Inglés |
|:---:|:---|:---|
| Abril | Álvaro de Lugo ha de recibir el dinero «desde el p[un]to que se metiere y fuere puesto en los cofres hasta la ribera del agua», donde se ha de meter «en el batel para pasarlo a Fuenterrabía». | Álvaro de Lugo is to take charge of the money «from the moment it is put and placed in the chests down to the water's edge», where it is to be loaded «onto the boat to take it across to Fuenterrabía». |
| Abril | «Si por parte del dicho rey de Francia se pidiere más prorrogación, que se le debe dar», pero «por tales medios que no se les dé ocasión de sospecha de rotura». | «If a further extension is asked for on behalf of the said King of France, it should be granted», but «in such a way that they are given no occasion to suspect a break». |
| Abril | Los príncipes «no deben en ninguna manera ser tornados atrás de donde hubieren llegado». «La cristianísima reina, pues ha llegado a Vitoria, parece que debe esperar allí.» | The princes «should on no account be taken back from where they have reached». «The Most Christian Queen, since she has reached Vitoria, should, it seems, wait there.» |
| Abril | El Condestable propone que «el dinero se entregase y recibiese en dos vezes, y así también los príncipes: primero el duque y después el delfín». | The Constable proposes that «the money should be handed over and received in two instalments, and the princes likewise: first the Duke and then the Dauphin». |
| Abril | Sobre sobornar a franceses: «los franceses no [son] tan fáciles para atraerlos por estas maneras, […] y si se entendiese [o] sintiese la materia, podría traer inconveniente». | On bribing Frenchmen: «the French are not so easy to win over by such means, […] and if the matter were understood or sensed, it could cause trouble». |
| Julio | Le parecen bien «los medios que procurábades», especialmente «lo de echarles la canal a la parte de Francia, y que el trueque se hiziese en el arenal de la parte de Fuenterrabía». | He approves «the means you were seeking», especially «putting the channel on the French side, and having the exchange made on the sandbank on the Fuenterrabía side». |
| Julio | La entrega estaba concertada «a qu[in]ze de junio», y luego la prórroga «se alargó y señaló para 27 de ju[n]io». | The handover had been agreed «for the fifteenth of June», and then the extension «was prolonged and set for 27 June». |
| Julio | Deja al Condestable y a Praet decidir «lo que toca al dicho punto de hazerse el trueque en el arenal o en la canal», con el parecer de «las personas que estuvieren señaladas para ir en el barco». | He leaves the Constable and Praet to settle «the matter of making the exchange on the sandbank or in the channel», with the advice of «the persons appointed to go in the boat». |
| Julio | Agradece «el aviso que me dais de lo que entendéis que se haze gente de guerra en esas fronteras de Francia», y que el conde de Alcaudete «no se ausente de Pamplona». | He thanks him for «the warning you give me of what you understand about men of war being raised on those frontiers of France», and asks that the Count of Alcaudete «not leave Pamplona». |

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una **sustitución con homófonos**, manual, de las que usaba la cancillería de Carlos V: cada signo vale una letra (dos signos, las dobles «ll» y «rr»), y las letras más corrientes (a, e, o, r, u…) tienen dos o tres signos para que no se repitan tanto. Hay también **nulos**, signos que no valen nada, y al menos dos signos que valen una **palabra entera**. No se marcan los espacios entre palabras.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** solo con la carta de abril, buscando la tabla que da castellano, y **comprobada** en la de julio (prueba 3). Abajo, la tabla de edición: la sellada más los signos raros y tres correcciones.

![Dos líneas de la carta de julio y, debajo, en rojo, las letras que valen sus signos y la frase leída: y que el trueque se hiziese en el arenal de la parte de Fuenterrabía](docs/img/trueque_arenal.jpg)

*Carta del 8 de julio, f. 548r, líneas 17 y 18. Debajo, en rojo, lo que valen los signos, letra a letra, y la frase separada en palabras. Foto: Biblioteca Nacional de España, Mss/991, CC BY 4.0; recortada y con la lectura añadida.*

**1. Letra y signos.** Entre paréntesis, cuántas veces sale cada signo en las dos cartas. La forma del signo, como se ha transcrito ([protocolo](analisis/protocolo_transcripcion.md)).

| Letra | Signos |
|:---:|:---|
| **a** | `e` o con raya horizontal (456) · `p` p (163) |
| **b** | `+` cruz o t (53) |
| **c** | `8` 8 (161) · `u` u (51) |
| **d** | `3` 3 (270) · `6t` 6 con «t» volada (1) |
| **e** | `x` x (665) · `H` dos palos con una barra (258) |
| **f** | `g` 9 con cola larga curva (49) |
| **g** | `7` 7 (77) |
| **h** | `W` dos círculos bajo una raya (72) |
| **i** | `m` m (250) · `P` p cruzada con o al pie (81) |
| **l** | `q` 9 con gancho (255) |
| **ll** | `mp` m y p enlazadas con o volada (17) |
| **m** | `R` p con lazo (71) |
| **n** | `L` L con o volada (378) |
| **ñ** | `S` 8 con «e» volada (2) |
| **o** | `0` o con punto dentro (292) · `#` almohadilla (158) |
| **p** | `F` arco con f cruzada (163) |
| **q** | `&` 8 abierto por arriba (135) |
| **r** | `O` dos círculos unidos por una raya (284) · `Y` y con palitos y o volada (87) |
| **rr** | `Q` círculo con punto y doble cruz debajo (10) |
| **s** | `I` I con barra cruzada (416) · `G` g con cruz encima y puntos (6) · `J` signo raro (5) |
| **t** | `A` A con o volada (195) |
| **u** | `M` m con o volada (165) · `N` n con o volada (148) |
| **x** | `Ln` L con «no» volado (6) |
| **y** | `D` d redonda cruzada con o volada (92) |
| **z** | `E` e tachada (28) |

**2. Nulos.** Salen casi siempre al principio o al final de un pasaje cifrado, y al quitarlos el texto queda sin huecos (inferido): `4` 4 con «mo» volado (36) · `Lt` L con «to» volado (33) · `p=` p con el pie cruzado dos veces (20) · `B` b cruzada con o (10) · `Z` d redonda con L (2) · `4'` 4 con marca (1).

**3. Palabras y números.** `ben` la sílaba «ben» escrita (2) = *el rey de Francia* (conjetura por el sentido) · `en` la sílaba «en» escrita (2) = *la emperatriz* (conjetura por el sentido) · `27` el número 27 (1) = 27, en «señaló para 27 de junio» · `GT` número sin leer (1) = una fecha, sin leer.

**4. Notas.** `D` = y, `E` = z y `mp` = ll son correcciones de edición: en la tabla sellada valían a, d y l. `mp` = ll y `Q` = rr encajan en todas sus apariciones (17 y 10). La «c» se escribe con `8` en abril y casi siempre con `u` en julio. En la ortografía de la época u y v, i y j, y la x y la j se confunden.

**Cuánta seguridad hay.** De los 5.628 signos de las dos cartas, 5.302 (94 %) tienen el valor de la tabla sellada que pasó la prueba; 137 (2 %) son las tres correcciones; 80 (1 %) son signos raros con valor probable; 7 (menos del 1 %) son conjeturas o números; y 102 (2 %) son nulos. Además hay 40 sitios donde un signo queda tapado por el margen o no se lee. Eso mide la clave, no los errores al mirar cada signo.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### Lectura revisada: dos signos dobles y dos frases corregidas · 26 de diciembre de 2026

![Dos líneas de la carta de julio, en cifra, con su lectura debajo en rojo: de lo que toca a la fortificación desa villa y San Sebastián](docs/img/desa_villa.jpg)

*Folio 549v, líneas 13 y 14. La primera línea acaba junto al margen; la segunda empieza por «uilla». Foto: Biblioteca Nacional de España, Mss/991, CC BY 4.0; recortada y con la lectura añadida.*

**En una frase:** hemos cotejado la lectura, letra a letra, con lo que da la clave, y hemos corregido lo que no coincidía.

- **Dos signos valen letras dobles:** `mp` es «ll» y `Q` es «rr». Encajan en todas sus apariciones (17 y 10).
- **Un nombre que faltaba:** donde poníamos «[…]uila», la carta de julio dice «des[a] villa y San Sebastián». Será Fuenterrabía (inferido): la carta de abril habla en claro de fortificar las dos.
- **Una frase en claro que nos habíamos saltado** en abril: «y todo lo demás es fácil al rey de cumplir».
- **Dos errores de la primera lectura:** no es «Prometió que todavía os escribiría», sino «pero que todavía os escribiría», y quien escribiría es el Emperador; no es «ni venga acá», sino «ni venga ahí».
- **Arreglos que no estaban marcados:** ahora va entre corchetes toda letra que ponemos nosotros, y la lectura dice qué ortografía hemos normalizado.

La tabla sellada y las pruebas no cambian.

---

### La clave, comprobada en la carta reservada, y la primera lectura · 25 de diciembre de 2026

![Cinco líneas de la carta de abril, una en castellano y cuatro en cifra, y debajo su lectura en rojo: que el dinero se entregase y recibiese en dos vezes, y así también los príncipes, primero el duque y después el delfín](docs/img/duque_y_delfin.jpg)

*Folio 460r, líneas 15 a 19. Arriba, en claro, «En lo que vos el condestable dezís que os parece que sería buen medio que…»; sigue la cifra, y debajo, en rojo, su lectura. Foto: Biblioteca Nacional de España, Mss/991, CC BY 4.0; recortada y con la lectura añadida.*

**En una frase:** la clave de una carta ha leído la otra, que no se había mirado.

- **Se transcribieron las dos cartas,** 5.628 signos, sin ninguna clave. La de julio se copió sin intentar leerla.
- **Primer intento fallido (prueba 1):** la búsqueda se quedaba atascada en un falso texto («ses dee ses…»).
- **Con una búsqueda mejor (prueba 2)** la carta de abril da castellano de corrido. La variante con sílabas no se aplicó: sus controles no distinguían castellano de signos barajados.
- **La tabla de abril, sellada, lee julio (prueba 3):** 61 % de cobertura, frente al 16 % con los signos barajados.
- **Edición:** después se dio valor a los signos raros y se corrigieron dos (`D` = y, `E` = z). Eso ya no es una prueba independiente.

**Predicciones que fallaron.** La prueba 1 no daba texto con el método de entonces. La prueba 2 y la 3 se cumplieron.

**Lo que no se puede afirmar.** Que la lectura sea exacta letra a letra, ni que seamos los primeros en leerla.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Una letra por signo, con la búsqueda sencilla? (abril) | **No sale texto**: la búsqueda cae en un falso óptimo; el control positivo sí funcionaba |
| 2 | ¿Letras, o letras y sílabas, con una búsqueda que castiga frecuencias impropias? (abril) | **Letras: sí**. Cobertura 0,70; hacía falta 0,50. La variante con sílabas no pasó sus controles |
| 3 | ¿Lee la tabla sellada de abril la carta de julio, reservada? | **Sí**: cobertura 0,61; hacía falta 0,50, y con los signos barajados da 0,16 |
| 4 | ¿Se reconocen por la forma los signos que corta el pliegue? (abril, 21 sitios) | **No, con estas fotos.** La persona que hizo la prueba acertó 3 de los 10 controles; hacían falta 8. Esos sitios siguen como huecos |

## Lo siguiente

1. Fotos con más detalle y el tomo más abierto, para ver los finales de renglón que tapa el pliegue.
2. Que una persona experta en paleografía o en la época revise la lectura.
3. Una segunda transcripción independiente, a ser posible humana.
4. Transcribir también lo que va en claro al principio y al final de la carta de abril.
5. Buscar la clave de la época entre las reunidas por W. Luo para las cifras de Carlos V e Isabel de Portugal (1530-1539), por si coincide.

## Límites

- Una sola transcripción, hecha y repasada por el mismo lector.
- La medida es indirecta: cuánta parte del texto se puede partir en palabras del *Quijote* (1605). El castellano de 1530 se escribía de otra manera, así que la cobertura de un texto correcto no llega al 100 %.
- Los dos signos que parecen palabras enteras («el rey de Francia» y «la emperatriz») son conjeturas por el sentido.
- La predicción se guardó en el historial antes que el resultado, pero ese historial se hizo en el ordenador del autor y se publicó después.
- Quién es cada persona citada se deduce del contexto.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_1530.md`](lectura_carta_1530.md) | **Lectura** de las dos cartas, con notas |
| [`lectura_carta_1530.en.md`](lectura_carta_1530.en.md) | La misma lectura, en inglés |
| [`informe_carta_1530.md`](informe_carta_1530.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/transcripcion_v1_abril.txt`](resultados/transcripcion_v1_abril.txt) | Los signos de la carta de abril, línea a línea |
| [`resultados/transcripcion_v1_julio.txt`](resultados/transcripcion_v1_julio.txt) | Los signos de la carta de julio, línea a línea |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | Cómo se escribió cada signo |
| [`resultados/cortados_abril_regla.md`](resultados/cortados_abril_regla.md), [`cortados_abril_cuenta.txt`](resultados/cortados_abril_cuenta.txt) | La prueba 4: la regla, escrita antes, y la cuenta |
| [`analisis/tabla_1530.py`](analisis/tabla_1530.py) | La tabla sellada con que se hizo la prueba 3 |
| [`analisis/edicion_1530_v3.py`](analisis/edicion_1530_v3.py) | La tabla de edición, con los cambios posteriores ([v2](analisis/edicion_1530.py), la de la primera lectura) |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11 con NumPy; para las figuras, también Pillow. Las fotos no se incluyen: se descargan del visor de la BNE siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md). Como muestra de castellano se usa el *Quijote* del Proyecto Gutenberg (libro 2000, en texto plano), que tampoco se incluye.

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_letras_silabas.py . pg2000.txt letras carta
python3 -I analisis/prueba_reserva.py . pg2000.txt
python3 -I analisis/edicion_1530_v3.py . julio
```

La primera orden compara huellas; la segunda repite la búsqueda de la clave en abril (unos dos minutos); la tercera repite la prueba 3; la cuarta da la carta de julio letra a letra. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Papeles varios relativos al reinado de Carlos I*, Mss/991, imágenes 435 a 439 y 527 a 529 ([ficha](https://bnedigital.bne.es/bd/es/card?id=12f2e5ee-9cc8-4d07-9702-3653c649a3ce)), CC BY 4.0.
- La pista de que la carta estaba sin descifrar viene de Cyphersolver ([entrada 11983](https://cyphersolver.com/solve/11983.html)).
- Muestra de castellano: Miguel de Cervantes, *Don Quijote de la Mancha*, edición del [Proyecto Gutenberg](https://www.gutenberg.org/ebooks/2000), dominio público.

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
