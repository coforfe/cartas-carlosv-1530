"""Prueba 3: aplica la tabla sellada (sacada de abril) a la carta de julio, que no se usó para obtenerla. Uso: python3 -I analisis/prueba_reserva.py . <corpus.txt>"""
import sys, re, random, json, unicodedata
from pathlib import Path
from collections import Counter
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R/"analisis"))
from tabla_1530 import TABLA, NULOS
def norm(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
    return re.sub("[^a-z ]", "", re.sub(r"\s+", " ", t.replace("v", "u").replace("j", "i").replace("k", "c").replace("w", "u")))
raw = open(sys.argv[2], encoding="utf-8").read(); raw = norm(raw[len(raw)//50: -len(raw)//25]); corte = len(raw)*9//10
pal = Counter(w for w in raw[:corte].split() if len(w) >= 3); DIC = {w for w, n in pal.items() if n >= 3}
def cobertura(t):
    best = [0]*(len(t)+1)
    for i in range(1, len(t)+1):
        best[i] = best[i-1]
        for L in range(3, min(14, i)+1):
            if t[i-L:i] in DIC: best[i] = max(best[i], best[i-L]+L)
    return best[-1]/max(1, len(t))
def pasajes(f):
    pas, act = [], []
    for l in open(f):
        if l[0] == "#": continue
        for i, tr in enumerate(re.split(r"\[[^\]]*\]", l.rstrip("\n").split(" ", 1)[1])):
            if i: pas.append(act); act = []
            for s in tr.split():
                s = s.rstrip("?")
                if s in NULOS or s in ("", "_"):
                    if act and s != "4": pas.append(act); act = []
                elif s != "/": act.append(s)
    return [p for p in pas + [act] if p]
def mide(pas):
    trozos = []
    for p in pas:  # un signo sin valor corta el trozo
        cur = ""
        for s in p:
            if s in TABLA: cur += TABLA[s]
            else: trozos.append(cur); cur = ""
        trozos.append(cur)
    tz = [t for t in trozos if len(t) >= 8]
    return sum(map(len, tz)) and sum(cobertura(t)*len(t) for t in tz)/sum(map(len, tz)), tz
jul = pasajes(R/"resultados/transcripcion_v1_julio.txt")
cov, tz = mide(jul)
rnd = random.Random(20300003); pl = [s for p in jul for s in p]; rnd.shuffle(pl); it = iter(pl)
cneg, _ = mide([[next(it) for _ in p] for p in jul])
n = len(pl); sin = sum(s not in TABLA for s in pl)
out = dict(prueba=3, signos_julio=n, sin_valor=sin, cobertura_julio=round(cov, 3), cobertura_barajado=round(cneg, 3), texto=" | ".join(tz))
(R/"resultados/prueba3_reserva_julio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print({k: v for k, v in out.items() if k != "texto"}); print(out["texto"][:1500])
