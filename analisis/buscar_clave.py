"""Busca una sustitución letra a letra con varios signos por letra, SOLO con la carta de abril. Uso: python3 -I analisis/buscar_clave.py . corpus.txt {carta|positivo|negativo}
Nulos supuestos: 4 Lt p= B (salen casi siempre en los bordes de los pasajes)."""
import sys, re, random, json, unicodedata
from pathlib import Path
import numpy as np
R = Path(sys.argv[1]).resolve(); modo = sys.argv[3]; SEED = 20300001; rnd = random.Random(SEED)
ABC = "abcdefghilmnopqrstuxyz"; K = len(ABC); IX = {c: i for i, c in enumerate(ABC)}
def norm(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
    return re.sub("[^a-z]", "", t.replace("v", "u").replace("j", "i").replace("k", "c").replace("w", "u"))
c = open(sys.argv[2], encoding="utf-8").read(); c = norm(c[len(c)//50: -len(c)//25])
corte = len(c)*9//10; ent = np.array([IX[x] for x in c[:corte] if x in IX])
g = np.zeros(K**4); np.add.at(g, ((ent[:-3]*K+ent[1:-2])*K+ent[2:-1])*K+ent[3:], 1)
LP = np.log10((g+0.05)/(g.sum()+0.05*K**4))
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
C = {}
for p in pas:
    for s in p: C[s] = C.get(s, 0)+1
raros = {s for s in C if C[s] < 5}; sig = sorted(s for s in C if s not in raros); S = {s: i for i, s in enumerate(sig)}
seq = [[S[s] for s in p if s in S] for p in pas]
if modo == "negativo":
    pl = [s for p in seq for s in p]; rnd.shuffle(pl); it = iter(pl); seq = [[next(it) for _ in p] for p in seq]
if modo == "positivo":
    n = sum(map(len, seq)); ini = rnd.randrange(corte, len(c)-n-9); t = [IX[x] for x in c[ini:ini+n+50] if x in IX][:n]
    fr = np.bincount(t, minlength=K); reparto = list(range(K))
    while len(reparto) < len(sig): reparto.append(int(np.argmax([fr[k]/(1+reparto.count(k)) for k in range(K)])))
    hom = {k: [i for i, r in enumerate(reparto) if r == k] for k in range(K)}
    it = iter(t); seq = [[rnd.choice(hom[next(it)]) for _ in p] for p in seq]; ver = np.array(reparto[:len(sig)])
Q = np.array([p[i:i+4] for p in seq for i in range(len(p)-3)]); nQ = len(Q)
don = [np.unique(np.where(Q == i)[0]) for i in range(len(sig))]
def pts(k, q): a = k[q]; return LP[((a[:, 0]*K+a[:, 1])*K+a[:, 2])*K+a[:, 3]]
def baja(semilla):
    r = random.Random(semilla); k = np.array([r.randrange(K) for _ in sig]); v = pts(k, Q); N = 9000; mejor = (v.sum(), k.copy())
    for it in range(N):
        T = 14*(1-it/N)**1.5+0.05; i = r.randrange(len(sig)); k2 = k.copy()
        if r.random() < .5: k2[i] = r.randrange(K); idx = don[i]
        else: j = r.randrange(len(sig)); k2[i], k2[j] = k[j], k[i]; idx = np.union1d(don[i], don[j])
        if not len(idx): continue
        nv = pts(k2, Q[idx]); d = nv.sum()-v[idx].sum()
        if d > 0 or r.random() < 10**(d/T): k = k2; v[idx] = nv
        if v.sum() > mejor[0]: mejor = (v.sum(), k.copy())
    return mejor
res = sorted((baja(SEED+100+i) for i in range(12)), key=lambda x: -x[0])
print(modo, "signos", sum(map(len, seq)), "puntos por grupo de 4:", [round(x[0]/nQ, 3) for x in res])
k = res[0][1]
if modo == "positivo": print("aciertos (peso):", round(np.mean([k[s] == ver[s] for p in seq for s in p]), 3))
else:
    print({ABC[a]: [sig[i] for i in range(len(sig)) if k[i] == a] for a in range(K) if a in k})
    print(" | ".join("".join(ABC[k[s]] for s in p) for p in seq)[:2500])
