"""Prueba por la forma de los signos cortados o dudosos de la carta de abril de 1530 (BNE, Mss/991, ff. 457-460).
Una persona, sin conocer la clave ni la lectura, elige en una cartilla el signo entero que mejor casa con cada recorte.
Uso: python3 analisis/cortados_abril.py . SALIDA      (necesita PIL y las fotos de datos/derivados, que no van a git)
Semilla: 20300004. Escribe SALIDA/cartilla.png, SALIDA/items.png y SALIDA/solucion.json (para revisar), SALIDA/cortados_abril.html (la prueba) y SALIDA/ciego/."""
import sys, json, random, base64, io
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
R = Path(sys.argv[1]).resolve(); S = Path(sys.argv[2]).resolve(); S.mkdir(parents=True, exist_ok=True)
F = {n: Image.open(R/f"datos/derivados/img{n}.jpeg").convert("RGB") for n in (436, 437, 438, 439)}
# Cartilla: signo -> (imagen, x0, x1, y0, y1), ejemplos enteros de la misma carta
C = {"e": (437,1264,1300,340,372), "+": (437,1300,1332,340,372), "P": (437,1324,1374,340,392), "x": (437,1376,1404,342,374), "L": (437,1403,1434,330,364),
     "&": (437,1437,1470,330,370), "M": (437,1470,1506,332,368), "I": (437,1543,1575,335,366), "m": (437,1624,1656,180,206), "F": (437,1630,1688,330,376),
     "0": (437,1682,1704,340,366), "O": (437,1703,1742,340,366), "A": (437,1354,1398,160,202), "7": (437,1550,1582,182,214), "8": (436,1650,1682,614,650),
     "#": (437,1661,1693,172,204), "Y": (437,1246,1332,200,242), "N": (437,1484,1516,200,234), "3": (436,2086,2118,468,506), "H": (436,2120,2154,466,504),
     "q": (436,2146,2180,466,508), "W": (437,704,756,500,532), "E": (437,464,508,542,578), "Ln": (438,498,540,1074,1112), "R": (437,1690,1730,568,614), "p": (436,1616,1644,612,660),
     "g": (436,1574,1614,1140,1196), "D": (436,1660,1712,690,728), "4": (436,1760,1828,646,704), "mp": (436,1860,1914,606,658), "Lt": (437,1722,1784,158,206)}
# Sitios por juzgar: nombre -> (imagen, x0 y x1 del signo, y0, y1, signo que pide la lectura)
J = {"457v.07": (436,1144,1163,482,514,"e"), "457v.27": (436,1140,1163,1408,1444,"# H 0"), "458v.11": (437,1147,1163,620,656,"Ln"), "458v.12": (437,1148,1163,652,692,"H # 0"),
     "458v.20": (437,1139,1163,1000,1040,"x"), "458v.21": (437,1150,1163,1042,1076,"e p"), "458v.23": (437,1148,1163,1114,1152,"F"), "459v.21": (438,1149,1164,1006,1044,"M N"),
     "459v.22": (438,1142,1163,1064,1106,"q"), "459v.23": (438,1146,1164,1100,1130,"e p"), "459v.32": (438,1144,1163,1516,1550,"e p"), "460v.12": (439,1147,1164,792,834,"x"),
     "460v.15a": (439,1140,1152,908,944,"0 # H"), "460v.15b": (439,1149,1164,900,944,"L"), "460v.16": (439,1149,1165,944,988,"F"),
     "458v.08": (437,798,832,500,532,"M N"), "458v.26": (437,570,604,1240,1282,"M N"), "458r.08": (436,1912,1942,478,522,"q"), "458r.13": (436,1550,1590,690,722,"D"), "458r.23": (436,1806,1846,1138,1176,"m P"), "459r.02": (437,1536,1560,210,242,"8")}
# Controles: signos enteros de lectura segura, tapados como si los cortara el pliegue; se deja a la vista la parte izquierda indicada
K = {"c1": (437,262,314,492,530,"F",.5), "c2": (437,302,336,500,546,"q",.55), "c3": (437,566,610,488,530,"A",.45), "c4": (437,490,520,502,534,"x",.55), "c5": (437,632,658,502,534,"3",.5),
     "c6": (437,662,692,502,532,"#",.5), "c7": (437,462,490,494,526,"I",.5), "c8": (437,598,632,500,530,"e",.55), "c9": (437,804,846,1252,1280,"O",.5), "c10": (437,880,914,1240,1280,"M",.55)}
def rec(n, x0, x1, y0, y1, z): return ImageOps.autocontrast(F[n].crop((x0, y0, x1, y1)), cutoff=1).resize(((x1-x0)*z, (y1-y0)*z), Image.LANCZOS)
def item(n, x0, x1, y0, y1, corte=None):
    z = 7; izq = 56; der = 5 if corte is None else 0
    if corte is not None: x1 = x0 + round((x1-x0)*corte)
    im = Image.new("RGB", ((izq + x1 - x0 + der + 12)*z, (y1-y0+16)*z), (120, 112, 104))
    g = rec(n, x0-izq, x1+der, y0-8, y1+8, z); im.paste(g, (0, 0))
    d = ImageDraw.Draw(im)
    if corte is not None: d.rectangle((g.width, 0, g.width+6, im.height), fill=(40, 30, 26))
    a, b = izq*z, (izq+x1-x0)*z
    for y, s in ((6, 1), (im.height-7, -1)): d.line((a, y, b, y), fill=(200, 30, 30), width=4); d.line((a, y, a, y+14*s), fill=(200, 30, 30), width=4); d.line((b, y, b, y+14*s), fill=(200, 30, 30), width=4)
    return im
def b64(im): o = io.BytesIO(); im.save(o, "JPEG", quality=88); return "data:image/jpeg;base64," + base64.b64encode(o.getvalue()).decode()
rng = random.Random(20300004)
sg = sorted(C); rng.shuffle(sg); letra = {s: str(i+1) for i, s in enumerate(sg)}
T = [(k, item(*v[:5]), v[5].split()) for k, v in J.items()] + [(k, item(*v[:5], corte=v[6]), [v[5]]) for k, v in K.items()]
rng.shuffle(T)
json.dump({"cartilla": {v: k for k, v in letra.items()}, "items": [{"n": i+1, "sitio": k, "pide": p, "letras": [letra[s] for s in p]} for i, (k, _, p) in enumerate(T)]}, open(S/"solucion.json", "w"), ensure_ascii=False, indent=1)
def hoja(ims, col, w, h, nom):
    P = Image.new("RGB", (col*w, -(-len(ims)//col)*h), "white"); d = ImageDraw.Draw(P)
    for i, (t, im) in enumerate(ims):
        im = im.copy(); im.thumbnail((w-8, h-20)); x, y = (i % col)*w, (i//col)*h; P.paste(im, (x+4, y+16)); d.text((x+4, y+2), t, fill=(200, 0, 0))
    P.save(S/nom)
cart = [(letra[s], rec(*C[s], 5)) for s in sg]
hoja([(f"{l} = {s}", i) for (l, i), s in zip(cart, sg)], 8, 200, 210, "cartilla.png"); hoja([(f"{i+1} {k} {'/'.join(p)}", im) for i, (k, im, p) in enumerate(T)], 5, 370, 250, "items.png")
B = S/"ciego"; B.mkdir(exist_ok=True); S0 = S; S = B      # mismas laminas sin nombres de signo, para un lector que no conoce la clave
hoja(cart, 8, 200, 210, "cartilla.png")
for j in range(0, len(T), 8): hoja([(str(i+1), im) for i, (k, im, p) in list(enumerate(T))[j:j+8]], 4, 470, 330, f"recortes_{j//8+1}.png")
S = S0
print("cartilla", len(C), "sitios", len(J), "controles", len(K))
H = (R/"analisis/cortados_abril_plantilla.html")
if H.exists():
    t = H.read_text(encoding="utf8").replace("/*DATOS*/", "const CART=" + json.dumps([[l, b64(i)] for l, i in cart]) + ";const ITEMS=" + json.dumps([b64(im) for _, im, _ in T]) + ";")
    (S/"cortados_abril.html").write_text(t, encoding="utf8")
