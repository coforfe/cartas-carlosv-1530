"""Cuenta una respuesta de la prueba de signos cortados con la regla de resultados/cortados_abril_regla.md.
Uso: python3 -I analisis/cortados_abril_cuenta.py SOLUCION.json RESPUESTA.txt   (RESPUESTA lleva la linea «CORTADOS 1:n 2:n ...»)"""
import sys, json, re
S = json.load(open(sys.argv[1], encoding="utf8")); t = open(sys.argv[2], encoding="utf8").read()
R = {int(a): b for a, b in re.findall(r"(\d+):(\d+|-)", re.search(r"CORTADOS[^\n]*", t).group())}
assert sorted(R) == [i["n"] for i in S["items"]], "faltan recortes"
ok = {True: 0, False: 0}; tot = {True: 0, False: 0}
for i in sorted(S["items"], key=lambda i: (i["sitio"][0] == "c", i["sitio"])):
    c = i["sitio"][0] == "c"; r = R[i["n"]]; bien = r in i["letras"]; ok[c] += bien; tot[c] += 1
    print(f'{i["sitio"]:9} pide {"/".join(i["pide"]):7} elegido {S["cartilla"].get(r, "no se ve"):9} {"SI" if bien else "no"}')
print(f"controles {ok[True]} de {tot[True]} (hacen falta 8); sitios {ok[False]} de {tot[False]}; la prueba {'VALE' if ok[True] >= 8 else 'NO VALE'}")
