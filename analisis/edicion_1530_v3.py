"""Tabla de edición v3 (2026-12-26; no es la sellada): la v2 (`edicion_1530.py`) con `mp` = ll y `Q` = rr, que encajan en todas sus apariciones (17 y 10).
Saca el texto literal de las dos cartas, con lo cifrado en minúsculas y lo que va en claro entre corchetes.
Uso: python3 -I analisis/edicion_1530_v3.py . {abril|julio}"""
import sys, re
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R/"analisis"))
from tabla_1530 import TABLA, NULOS
EDICION = dict(TABLA)
EDICION.update({
    "D": "y",      # corrige la tabla sellada: «_ joyas», «_ que», «a_a» = aya (probable)
    "E": "z",      # corrige la tabla sellada: «ha_er», «hi_iese» (probable)
    "u": "c",      # julio: «prin_ipes», «_analal», «re_ebimiento» (probable; en abril la «c» es casi siempre «8»)
    "mp": "ll",    # corrige la tabla sellada, que solo admitía una letra por signo (l): «e_as», «de_o», «a_y», «_egado», «aque_a» (17 de 17)
    "Q": "rr",     # «_ecebir», «fuente_abia», «co_eo», «gue_a», «po_ogacion» (10 de 10)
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
