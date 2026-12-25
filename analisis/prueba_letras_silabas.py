"""Prueba 2: ¿la cifra de abril mezcla letras y sílabas? SOLO con la carta de abril (julio sigue reservada).
Uso: python3 -I analisis/prueba_letras_silabas.py . <corpus.txt> {letras|silabas} {carta|positivo|negativo}
Busca una tabla signo -> unidad (una letra, o en la variante 'silabas' también una de las parejas de letras más corrientes) que dé
castellano. Mide el texto obtenido con grupos de 4 letras y castiga que las letras salgan con frecuencias impropias del castellano
(eso evita el falso óptimo «sesese» de la prueba 1). Después mide qué parte del texto se cubre con palabras de 3 o más letras."""
import sys, re, random, json, unicodedata
from pathlib import Path
import numpy as np
R = Path(sys.argv[1]).resolve(); var, modo = sys.argv[3], sys.argv[4]
SEED = 20300002; rnd = random.Random(SEED)
ABC = "abcdefghilmnopqrstuxyz"; K = len(ABC); IX = {c: i for i, c in enumerate(ABC)}
def norm(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
    t = t.replace("v", "u").replace("j", "i").replace("k", "c").replace("w", "u")
    return re.sub("[^a-z ]", "", re.sub(r"\s+", " ", t))
raw = open(sys.argv[2], encoding="utf-8").read(); raw = norm(raw[len(raw)//50: -len(raw)//25])
corte = len(raw)*9//10; ent = raw[:corte].replace(" ", ""); prueba = raw[corte:]
E_ = np.array([IX[x] for x in ent])
g = np.zeros(K**4); np.add.at(g, ((E_[:-3]*K+E_[1:-2])*K+E_[2:-1])*K+E_[3:], 1)
LP = np.log10((g+0.05)/(g.sum()+0.05*K**4))
U1 = np.bincount(E_, minlength=K)/len(E_)
bi = {}
for a, b in zip(ent, ent[1:]): bi[a+b] = bi.get(a+b, 0)+1
DIG = [d for d, _ in sorted(bi.items(), key=lambda x: -x[1])[:16]] if var == "silabas" else []
UNI = list(ABC)+DIG; NU = len(UNI); UL = [[IX[c] for c in u] for u in UNI]
from collections import Counter
pal = Counter(w for w in raw[:corte].split() if len(w) >= 3); DIC = {w for w, n in pal.items() if n >= 3}; MAXW = 14
def cobertura(t):
    best = [0]*(len(t)+1)
    for i in range(1, len(t)+1):
        best[i] = best[i-1]
        for L in range(3, min(MAXW, i)+1):
            if t[i-L:i] in DIC: best[i] = max(best[i], best[i-L]+L)
    return best[-1]/max(1, len(t))
NUL = {"4", "Lt", "p=", "B"}
pas, act = [], []
for l in open(R/"resultados/transcripcion_v1_abril.txt"):
    if l[0] == "#": continue
    for i, tr in enumerate(re.split(r"\[[^\]]*\]", l.rstrip("\n").split(" ", 1)[1])):
        if i: pas.append(act); act = []
        for s in tr.split():
            s = s.rstrip("?")
            if s in NUL or s in ("", "_"):
                if act and s != "4": pas.append(act); act = []
            elif s != "/": act.append(s)
pas.append(act); pas = [p for p in pas if p]
C = Counter(s for p in pas for s in p); sig = sorted(s for s in C if C[s] >= 5); S = {s: i for i, s in enumerate(sig)}; NS = len(sig)
seq = [[S[s] for s in p if s in S] for p in pas]; nsig = sum(map(len, seq))
ver = None
if modo == "negativo":
    pl = [s for p in seq for s in p]; rnd.shuffle(pl); it = iter(pl); seq = [[next(it) for _ in p] for p in seq]
if modo == "positivo":
    # castellano de la parte no usada para el modelo, partido en unidades (letras y, si la variante las usa, parejas) y cifrado con homófonos
    t = prueba.replace(" ", ""); ini = rnd.randrange(0, len(t)-3*nsig); t = t[ini:]
    tok, i = [], 0
    while len(tok) < nsig:
        if DIG and t[i:i+2] in DIG[:8] and rnd.random() < .8: tok.append(UNI.index(t[i:i+2])); i += 2
        else: tok.append(IX[t[i]]); i += 1
    fr = np.bincount(tok, minlength=NU).astype(float); usados = [u for u in range(NU) if fr[u] > 0]
    reparto = sorted(usados, key=lambda u: -fr[u])[:NS]
    while len(reparto) < NS: reparto.append(int(max(usados, key=lambda u: fr[u]/(1+reparto.count(u)))))
    hom = {u: [i for i, r in enumerate(reparto) if r == u] for u in set(reparto)}
    it = iter(tok); seq = [[rnd.choice(hom[u]) if u in hom else rnd.randrange(NS) for u in (next(it) for _ in p)] for p in seq]; ver = reparto
flat = np.array([s for p in seq for s in p]); pid = np.repeat(np.arange(len(seq)), [len(p) for p in seq])
ULEN = np.array([len(u) for u in UL]); U0 = np.array([u[0] for u in UL]); U1b = np.array([u[-1] for u in UL])
LAM = 2.0
def puntua(k):
    u = k[flat]; ln = ULEN[u]; n = ln.sum(); st = np.zeros(n, int); p2 = np.zeros(n, int)
    pos = np.cumsum(ln)-ln; st[pos] = U0[u]; d = ln == 2; st[pos[d]+1] = U1b[u[d]]; p2[pos] = pid; p2[pos[d]+1] = pid[d]
    ok = (p2[:-3] == p2[3:]); q = ((st[:-3]*K+st[1:-2])*K+st[2:-1])*K+st[3:]
    m = LP[q[ok]].mean(); f = np.bincount(st, minlength=K)/n
    kl = float(np.sum(f[f > 0]*np.log10(f[f > 0]/U1[f > 0])))
    return m-LAM*kl, st, p2
def baja(semilla, N=7000):
    r = random.Random(semilla); k = np.array([r.randrange(NU) for _ in sig]); v = puntua(k)[0]; mejor = (v, k.copy())
    for it in range(N):
        T = 0.08*(1-it/N)**2+0.001; k2 = k.copy(); i = r.randrange(NS)
        if r.random() < .6: k2[i] = r.randrange(NU)
        else: j = r.randrange(NS); k2[i], k2[j] = k[j], k[i]
        v2 = puntua(k2)[0]
        if v2 > v or r.random() < np.exp((v2-v)/T): k, v = k2, v2
        if v > mejor[0]: mejor = (v, k.copy())
    return mejor
res = sorted((baja(SEED+100+i) for i in range(10)), key=lambda x: -x[0]); k = res[0][1]
_, st, p2 = puntua(k); txt = "".join(ABC[c] for c in st)
cuts = np.flatnonzero(np.diff(p2))+1; trozos = [txt[a:b] for a, b in zip(np.r_[0, cuts], np.r_[cuts, len(txt)])]
cov = float(np.mean([cobertura(t) for t in trozos if len(t) >= 8]))
out = dict(prueba=2, variante=var, modo=modo, semilla=SEED, signos=int(nsig), puntos=[round(float(x[0]), 4) for x in res], cobertura=round(cov, 3))
if ver is not None: out["aciertos_signos"] = round(float(np.mean([k[s] == ver[s] for s in flat])), 3)
else: out["tabla"] = {UNI[a]: [sig[i] for i in range(NS) if k[i] == a] for a in range(NU) if a in k}; out["muestra"] = " | ".join(trozos)[:1200]
print(json.dumps(out, ensure_ascii=False))
(R/f"resultados/prueba2_{var}_{modo}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
