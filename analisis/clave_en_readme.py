"""Escribe «La clave y el sistema de cifrado» entre las marcas <!-- clave --> de los dos README, a partir de la tabla de edición. No corregir a mano.
Uso: python3 -I analisis/clave_en_readme.py ."""
import sys, json, re
from pathlib import Path
from collections import Counter
R = Path(sys.argv[1]).resolve(); sys.argv = [sys.argv[0], str(R), "abril"]; sys.path.insert(0, str(R/"analisis"))
import edicion_1530_v3 as E
from tabla_1530 import TABLA
c = json.loads((R/"resultados/cuenta_signos_v1.json").read_text())
tot = Counter(c["abril"]["cuenta"]) + Counter(c["julio"]["cuenta"]); N = sum(tot.values())
FORMA = {  # código: (español, inglés)
    "e": ("o con raya horizontal", "o with a horizontal bar"), "p": ("p", "p"), "+": ("cruz o t", "cross or t"), "8": ("8", "8"),
    "u": ("u", "u"), "3": ("3", "3"), "6t": ("6 con «t» volada", "6 with raised «t»"), "x": ("x", "x"), "H": ("dos palos con una barra", "two strokes with a bar"),
    "g": ("9 con cola larga curva", "9 with a long curved tail"), "7": ("7", "7"), "W": ("dos círculos bajo una raya", "two circles under a bar"),
    "m": ("m", "m"), "P": ("p cruzada con o al pie", "crossed p with o at the foot"), "q": ("9 con gancho", "9 with a hook"),
    "mp": ("m y p enlazadas con o volada", "linked m and p with raised o"), "R": ("p con lazo", "looped p"), "L": ("L con o volada", "L with raised o"),
    "0": ("o con punto dentro", "o with a dot inside"), "#": ("almohadilla", "hash sign"), "F": ("arco con f cruzada", "arch with crossed f"),
    "&": ("8 abierto por arriba", "8 open at the top"), "O": ("dos círculos unidos por una raya", "two circles joined by a bar"),
    "Y": ("y con palitos y o volada", "y with strokes and raised o"), "Q": ("círculo con punto y doble cruz debajo", "dotted circle with a double cross below"),
    "I": ("I con barra cruzada", "I with a crossing bar"), "G": ("g con cruz encima y puntos", "g with a cross above and dots"), "J": ("signo raro", "rare sign"),
    "A": ("A con o volada", "A with raised o"), "M": ("m con o volada", "m with raised o"), "N": ("n con o volada", "n with raised o"),
    "Ln": ("L con «no» volado", "L with raised «no»"), "D": ("d redonda cruzada con o volada", "crossed round d with raised o"),
    "E": ("e tachada", "struck-through e"), "S": ("8 con «e» volada", "8 with raised «e»"),
    "4": ("4 con «mo» volado", "4 with raised «mo»"), "Lt": ("L con «to» volado", "L with raised «to»"), "p=": ("p con el pie cruzado dos veces", "p with a doubly crossed foot"),
    "B": ("b cruzada con o", "crossed b with o"), "Z": ("d redonda con L", "round d with L"), "4'": ("4 con marca", "marked 4"),
    "ben": ("la sílaba «ben» escrita", "the syllable «ben» written out"), "en": ("la sílaba «en» escrita", "the syllable «en» written out"),
    "27": ("el número 27", "the number 27"), "GT": ("número sin leer", "unread number")}
def fila(s, i): return f"`{s}` {FORMA[s][i]} ({tot.get(s, 0)})"
inv = {}
for s, v in E.EDICION.items(): inv.setdefault(v, []).append(s)
DOBLES = ("ll", "rr"); CORR = ("D", "E", "mp")
letras = sorted((v for v in inv if len(v) == 1 or v in DOBLES), key=lambda v: ("abcdefghijklmnñopqrstuvwxyz".index(v[0]), len(v)))
selladas = sum(tot.get(s, 0) for s in TABLA if s not in CORR); corregidas = sum(tot.get(s, 0) for s in CORR)
anad = [s for s in E.EDICION if s not in TABLA]; prob = sum(tot.get(s, 0) for s in anad if (len(E.EDICION[s]) == 1 or E.EDICION[s] in DOBLES) and s != "6t")
conj = sum(tot.get(s, 0) for s in anad if (len(E.EDICION[s]) > 1 and E.EDICION[s] not in DOBLES) or s == "6t"); nul = sum(tot.get(s, 0) for s in E.NULOS2)
otros = N - selladas - corregidas - prob - conj - nul
ileg = sum(1 for f in ("abril", "julio") for l in open(R/f"resultados/transcripcion_v1_{f}.txt") if l[0] != "#"
           for s in re.sub(r"\[[^\]]*\]", " ", l.split(" ", 1)[1]).split() if s in ("?", "_"))
PC = {"es": lambda x: "menos del 1 %" if 100*x/N < .5 else f"{100*x/N:.0f} %", "en": lambda x: "under 1%" if 100*x/N < .5 else f"{100*x/N:.0f}%"}
pc = PC["es"]
T = {"es": None}
T["es"] = dict(tit="## La clave y el sistema de cifrado",
  sis="**Qué sistema es.** Una **sustitución con homófonos**, manual, de las que usaba la cancillería de Carlos V: cada signo vale una letra (dos signos, las dobles «ll» y «rr»), y las letras más corrientes (a, e, o, r, u…) tienen dos o tres signos para que no se repitan tanto. Hay también **nulos**, signos que no valen nada, y al menos dos signos que valen una **palabra entera**. No se marcan los espacios entre palabras.",
  cla="**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** solo con la carta de abril, buscando la tabla que da castellano, y **comprobada** en la de julio (prueba 3). Abajo, la tabla de edición: la sellada más los signos raros y tres correcciones.",
  fig="![Dos líneas de la carta de julio y, debajo, en rojo, las letras que valen sus signos y la frase leída: y que el trueque se hiziese en el arenal de la parte de Fuenterrabía](docs/img/trueque_arenal.jpg)",
  pie="*Carta del 8 de julio, f. 548r, líneas 17 y 18. Debajo, en rojo, lo que valen los signos, letra a letra, y la frase separada en palabras. Foto: Biblioteca Nacional de España, Mss/991, CC BY 4.0; recortada y con la lectura añadida.*",
  t1="**1. Letra y signos.** Entre paréntesis, cuántas veces sale cada signo en las dos cartas. La forma del signo, como se ha transcrito ([protocolo](analisis/protocolo_transcripcion.md)).",
  cab="| Letra | Signos |\n|:---:|:---|",
  t2="**2. Nulos.** Salen casi siempre al principio o al final de un pasaje cifrado, y al quitarlos el texto queda sin huecos (inferido):",
  t3="**3. Palabras y números.**",
  pal={"[el rey de Francia]": "*el rey de Francia* (conjetura por el sentido)", "[emperatriz]": "*la emperatriz* (conjetura por el sentido)", "[27]": "27, en «señaló para 27 de junio»", "[fecha]": "una fecha, sin leer"},
  t4="**4. Notas.** `D` = y, `E` = z y `mp` = ll son correcciones de edición: en la tabla sellada valían a, d y l. `mp` = ll y `Q` = rr encajan en todas sus apariciones (17 y 10). La «c» se escribe con `8` en abril y casi siempre con `u` en julio. En la ortografía de la época u y v, i y j, y la x y la j se confunden.",
  seg=f"**Cuánta seguridad hay.** De los {N:,} signos de las dos cartas, {selladas:,} ({pc(selladas)}) tienen el valor de la tabla sellada que pasó la prueba; {corregidas:,} ({pc(corregidas)}) son las tres correcciones; {prob:,} ({pc(prob)}) son signos raros con valor probable; {conj:,} ({pc(conj)}) son conjeturas o números; y {nul:,} ({pc(nul)}) son nulos. Además hay {ileg} sitios donde un signo queda tapado por el margen o no se lee. Eso mide la clave, no los errores al mirar cada signo.")
pc = PC["en"]
T["en"] = dict(tit="## The key and the cipher system",
  sis="**What system it is.** A **homophonic substitution**, done by hand, of the kind used by Charles V's chancery: each sign stands for one letter (two signs, for the doubles «ll» and «rr»), and the commonest letters (a, e, o, r, u…) have two or three signs so that they repeat less. There are also **nulls**, signs that mean nothing, and at least two signs that stand for a **whole word**. Spaces between words are not marked.",
  cla="**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** from the April letter alone, by searching for the table that gives Spanish, and **tested** on the July letter (test 3). Below is the edition table: the sealed one plus the rare signs and three corrections.",
  fig="![Two lines of the July letter and, below in red, the letters their signs stand for and the sentence read: and that the exchange be made on the sandbank on the Fuenterrabía side](docs/img/trueque_arenal.jpg)",
  pie="*Letter of 8 July, f. 548r, lines 17 and 18. Below, in red, what the signs stand for, letter by letter, and the sentence split into words. Photo: Biblioteca Nacional de España, Mss/991, CC BY 4.0; cropped, reading added.*",
  t1="**1. Letter and signs.** In brackets, how many times each sign occurs in both letters. The shape of the sign, as transcribed ([protocol](analisis/protocolo_transcripcion.md), in Spanish).",
  cab="| Letter | Signs |\n|:---:|:---|",
  t2="**2. Nulls.** They almost always stand at the start or end of a cipher passage, and removing them leaves the text without gaps (inferred):",
  t3="**3. Words and numbers.**",
  pal={"[el rey de Francia]": "*the King of France* (guess from the sense)", "[emperatriz]": "*the Empress* (guess from the sense)", "[27]": "27, in «set for 27 June»", "[fecha]": "a date, unread"},
  t4="**4. Notes.** `D` = y, `E` = z and `mp` = ll are edition corrections: in the sealed table they were a, d and l. `mp` = ll and `Q` = rr fit at every occurrence (17 and 10). The letter «c» is written `8` in April and almost always `u` in July. In the spelling of the period u and v, i and j, and x and j are interchangeable.",
  seg=f"**How certain it is.** Of the {N:,} signs in both letters, {selladas:,} ({pc(selladas)}) have the value of the sealed table that passed the test; {corregidas:,} ({pc(corregidas)}) are the three corrections; {prob:,} ({pc(prob)}) are rare signs with a probable value; {conj:,} ({pc(conj)}) are guesses or numbers; and {nul:,} ({pc(nul)}) are nulls. There are also {ileg} places where a sign is hidden by the margin or illegible. This measures the key, not the errors in reading each sign.")
for idioma, nombre in (("es", "README.es.md"), ("en", "README.md")):
    t, i = T[idioma], (0 if idioma == "es" else 1)
    filas = [f"| **{v}** | " + " · ".join(fila(s, i) for s in sorted(inv[v], key=lambda s: -tot.get(s, 0))) + " |" for v in letras]
    pal = " · ".join(f"{fila(s, i)} = {t['pal'][v]}" for v, ss in inv.items() if len(v) > 1 and v not in DOBLES for s in ss)
    nulos = " · ".join(fila(s, i) for s in sorted(E.NULOS2, key=lambda s: -tot.get(s, 0)))
    cuerpo = "\n\n".join([t["tit"], t["sis"], t["cla"], t["fig"], t["pie"], t["t1"], t["cab"]+"\n"+"\n".join(filas), t["t2"]+" "+nulos+".", t["t3"]+" "+pal+".", t["t4"], t["seg"]])
    if idioma == "en": cuerpo = re.sub(r"(\d),(\d{3})", r"\1,\2", cuerpo)
    else: cuerpo = re.sub(r"(\d),(\d{3})", r"\1.\2", cuerpo)
    p = R/nombre; txt = p.read_text()
    a, b = txt.index("<!-- clave -->")+len("<!-- clave -->"), txt.index("<!-- /clave -->")
    p.write_text(txt[:a]+"\n"+cuerpo+"\n\n"+txt[b:])
assert otros == 0, otros
print(N, selladas, corregidas, prob, conj, nul, ileg)
