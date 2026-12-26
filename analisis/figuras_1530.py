"""Figuras de la página: recortes de las fotos de la BNE con un recuadro o con la lectura debajo. Uso: python3 -I analisis/figuras_1530.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]).resolve(); D = R/"datos/derivados"; O = R/"docs/img"; O.mkdir(parents=True, exist_ok=True)
F = "/System/Library/Fonts/Supplemental/Georgia.ttf"
ROJO = (190, 20, 20)
def con_lectura(n, box, lineas, nombre, ancho=1400):
    im = Image.open(D/f"img{n}.jpeg").convert("RGB").crop(box)
    k = ancho/im.width; im = im.resize((ancho, round(im.height*k)), Image.LANCZOS)
    f = ImageFont.truetype(F, 34); alto = 24+52*len(lineas)
    out = Image.new("RGB", (im.width, im.height+alto), "white"); out.paste(im, (0, 0)); d = ImageDraw.Draw(out)
    for i, t in enumerate(lineas): d.text((24, im.height+14+52*i), t, fill=ROJO, font=f)
    out.save(O/nombre, quality=88)
def con_recuadro(n, box, marcos, nombre, ancho=1400):
    im = Image.open(D/f"img{n}.jpeg").convert("RGB"); d = ImageDraw.Draw(im)
    for m in marcos: d.rectangle(m, outline=(220, 0, 0), width=5)
    im = im.crop(box); k = ancho/im.width; im.resize((ancho, round(im.height*k)), Image.LANCZOS).save(O/nombre, quality=88)
# 457v: del claro a la cifra («…y ponerse en los cofres con el dinero»)
con_recuadro(436, (200, 380, 1200, 630), [(250, 515, 950, 580), (290, 575, 935, 625)], "de_claro_a_cifra.jpg")
# 548r, líneas 16-19: el trueque en el arenal de Fuenterrabía
con_lectura(527, (1225, 983, 2330, 1085), ["…ayqueeltruequesehiziesee", "nelarenaldelapartedefuen…",
             "«… y que el trueque se hiziese en el arenal de la parte de Fuen[terrabía]»"], "trueque_arenal.jpg")
# 460r, líneas 15-19: el dinero en dos veces, primero el duque y después el delfín
con_lectura(438, (1240, 805, 2280, 1020), ["«… que el dinero se entregase y rrecibiese en dos vezes, y así",
             "tanbien los príncipes: primero el duque y después el doulfín» · lo mismo me…"], "duque_y_delfin.jpg")
# 549v, líneas 13-14: «desa villa y San Sebastián»
con_lectura(529, (190, 618, 1210, 722), ["deloquetocaalafortificaciondes[a]", "uillaysansebastian · ternemos cuydad[o]",
             "«De lo que toca a la fortificación desa villa y San Sebastián», tendremos cuidado…"], "desa_villa.jpg")
print(sorted(p.name for p in O.iterdir()))
