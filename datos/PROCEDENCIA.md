# Procedencia de los datos

Todas las descargas son del 2026-12-25, con permiso de la persona usuaria para estos ocho archivos y ninguno más. Los originales de `raw/` no se tocan.

## Biblioteca Nacional de España, Mss/991, imágenes 435 a 439 y 527 a 529

- **Obra:** «Papeles varios relativos al reinado de Carlos I», 571 h., identificador corto 0128432626. El visor tiene 554 imágenes.
- **Ficha:** https://bnedigital.bne.es/bd/es/card?id=12f2e5ee-9cc8-4d07-9702-3653c649a3ce
- **Derechos** (leídos en el visor): «Obra en dominio público. CC BY 4.0 o equivalente. Atribución a la Biblioteca Nacional de España».
- **Cómo:** botón «Descargar» del visor, «PDF de esta página», de una en una. El servidor llama igual a todos; aquí solo se ha cambiado el nombre
  (`analisis/recoger.py`, que comprueba que no haya repetidos).

| Archivo | Imagen | Folios (izq. / dcha.) | Carta | Bytes | Dimensiones (px) | Hora | SHA-256 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| `raw/bne_mss991_img435.pdf` | 435 | 456v (en blanco) / 457r | 21 de abril | 254.385 | 2357 × 1822 | 20:24 | `e2d60dcfdeeab239822934e86b00a33d26e2be3935fe914a390edc4327870fa5` |
| `raw/bne_mss991_img436.pdf` | 436 | 457v / 458r | 21 de abril | 360.686 | 2357 × 1822 | 20:26 | `6fea183c842d32e12055d9e0bc01c7a09106d39edf391a946f5dc0abab992f0b` |
| `raw/bne_mss991_img437.pdf` | 437 | 458v / 459r | 21 de abril | 355.728 | 2357 × 1822 | 20:28 | `e78bcc07eb35c6d4f70077822fd3315e8a85f1f33b330fd5cada0f98a0758fd9` |
| `raw/bne_mss991_img438.pdf` | 438 | 459v / 460r | 21 de abril | 343.231 | 2357 × 1822 | 20:28 | `968c25631adf7a35abfac5de544e34eba687f925ebf71ec0142dd0f4a056ef72` |
| `raw/bne_mss991_img439.pdf` | 439 | 460v / 461r | 21 de abril | 257.493 | 2357 × 1822 | 20:29 | `1e67008f92f052ebe46ef86003491b396f085918609bc948170a474cc7590d35` |
| `raw/bne_mss991_img527.pdf` | 527 | 547v (en blanco) / 548r | 8 de julio | 257.491 | 2418 × 1830 | 20:30 | `716b70614e1059014e4c951002691f074e824ce51ee265ef4cb4ceeb2e8137e1` |
| `raw/bne_mss991_img528.pdf` | 528 | 548v / 549r | 8 de julio | 372.525 | 2418 × 1830 | 20:36 | `d1ff66ca4549b869093f4feac2ccbf4af809e60f2d9169f00dea8d718a6479f6` |
| `raw/bne_mss991_img529.pdf` | 529 | 549v / 550r (en blanco) | 8 de julio | 242.360 | 2418 × 1830 | 20:33 | `1bbf2b9d3fe1e162a273fb0eb293f6f529d58afaeffa8a346388c4558cf1b140` |

**Comprobado:** cada PDF tiene una página; la fotografía se ha extraído sin cambios en `derivados/imgN.jpeg`; no hay repetidos. **Inferido:** los folios de la
izquierda, por la foliación de los rectos. El PDF lleva además una imagen pequeña que no se ve en la página y no se usa.
La resolución es menor que la del Mss/783 (unos 2.400 puntos de ancho frente a 3.200), pero los signos se leen bien al ampliar.
