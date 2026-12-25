"""Tabla de edición v2 (no es la sellada): la de `tabla_1530.py` más los signos raros, con su valor deducido del contexto.
Saca el texto literal de las dos cartas, con lo cifrado en minúsculas y lo que va en claro entre corchetes.
Uso: python3 -I analisis/edicion_1530.py . {abril|julio}"""
import sys, re
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R/"analisis"))
from tabla_1530 import TABLA, NULOS
EDICION = dict(TABLA)
EDICION.update({
    "D": "y",      # corrige la tabla sellada: «_ joyas», «_ que», «a_a» = aya (probable)
    "E": "z",      # corrige la tabla sellada: «ha_er», «hi_iese» (probable)
    "u": "c",      # julio: «prin_ipes», «_analal», «re_ebimiento» (probable; en abril la «c» es casi siempre «8»)
    "Q": "r",      # «_ecebir», «fuente_abia», «_esponderos» (probable)
    "J": "s",      # «los francese_», «medio_» (probable)
    "G": "s",      # «co_as», «co_a» (probable)
    "S": "ñ",      # «se_alo», «se_aladas» (probable)
    "Ln": "x",     # «e_presamente», «de_eis», «e_ecucion», «de_ar», «venta_a» (probable)
    "6t": "d",     # «calida_» (dudoso)
    "ben": "[el rey de Francia]",  # «cunpliendo el _ lo que es obligado» (conjetura: palabra entera)
    "en": "[emperatriz]",          # «hazerlo saber a la _ para que mande proveer» (conjetura: palabra entera)
    "27": "[27]",  # número: «señalo para 27 de junio»
    "GT": "[fecha]",  # número sin leer: «nuestra carta de _ del pasado»
})
NULOS2 = set(NULOS) | {"Z", "4'"}
def leer(carta):
    for l in open(R/f"resultados/transcripcion_v1_{carta}.txt"):
        if l[0] == "#": continue
        k, t = l.rstrip("\n").split(" ", 1); out = []
        for tr in re.split(r"(\[[^\]]*\])", t):
            if tr.startswith("["): out.append(tr); continue
            s = ""
            for x in tr.split():
                y = x.rstrip("?")
                s += "" if y in NULOS2 else EDICION.get(y, "/" if y == "/" else "_")
            if s: out.append(s)
        yield k, " ".join(out)
if __name__ == "__main__":
    for k, t in leer(sys.argv[2]): print(k, t)
