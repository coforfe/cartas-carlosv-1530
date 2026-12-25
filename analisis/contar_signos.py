"""Cuenta los signos de la transcripción v1 y mira si las dos cartas usan los mismos. No intenta leer nada. Uso: python3 -I analisis/contar_signos.py ."""
import sys, re, json
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve()
def leer(c):
    out = {}
    for l in open(R / f"resultados/transcripcion_v1_{c}.txt"):
        if l.startswith("#"): continue
        k, t = l.rstrip("\n").split(" ", 1); assert k not in out, k
        t = [s for s in re.sub(r"\[[^\]]*\]", " ", t).split() if s not in "/_?"]
        if t: out[k] = t
    return out
if __name__ == "__main__":
    res = {}
    for c in ("abril", "julio"):
        L = leer(c); T = [s for t in L.values() for s in t]; C = Counter(s.rstrip("?") for s in T); n = len(T)
        res[c] = dict(lineas=len(L), signos=n, dudosos=sum(s.endswith("?") for s in T), distintos=len(C),
                      coincidencia=round(sum(v*(v-1) for v in C.values())/n/(n-1), 4), cuenta=dict(C.most_common()))
        print(c, {k: v for k, v in res[c].items() if k != "cuenta"}); print("  ", " ".join(f"{k}:{v}" for k, v in C.most_common()))
    a, j = (res[c]["cuenta"] for c in ("abril", "julio"))
    print("solo en abril:", sorted(set(a)-set(j)), "| solo en julio:", sorted(set(j)-set(a)))
    (R / "resultados/cuenta_signos_v1.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
