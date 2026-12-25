"""Recortes ampliados de las páginas con cifra, en tiras solapadas, para transcribir. Uso: python3 -I analisis/recortes.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
R = Path(sys.argv[1]).resolve(); D = R / "datos/derivados"
PAG = {"457v": (436, 0), "458r": (436, 1), "458v": (437, 0), "459r": (437, 1), "459v": (438, 0), "460r": (438, 1), "460v": (439, 0),
       "548r": (527, 1), "548v": (528, 0), "549r": (528, 1), "549v": (529, 0)}
for f, (n, lado) in PAG.items():
    im = Image.open(D / f"img{n}.jpeg").convert("L"); W, H = im.size
    x0, x1 = ((210, 1185) if n < 500 else (190, 1210)) if lado == 0 else ((1225, 2270) if n < 500 else (1225, 2400))
    p = ImageOps.autocontrast(im.crop((x0, 120, x1, 1680)), cutoff=1)
    alto, paso = 330, 300
    for i, y in enumerate(range(0, p.height - 60, paso)):
        t = p.crop((0, y, p.width, min(y + alto, p.height)))
        t.resize((t.width * 2, t.height * 2), Image.LANCZOS).save(D / f"recortes/{f}_{i+1}.png")
print("hecho", len(list((D / "recortes").glob("*.png"))))
