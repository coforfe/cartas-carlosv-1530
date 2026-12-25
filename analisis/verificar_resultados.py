"""Huellas SHA-256 de resultados/. Uso: python3 -I analisis/verificar_resultados.py . huellas | comprobar   (para repetir la prueba 3: prueba_reserva.py)"""
import hashlib, sys
from pathlib import Path
RES = Path(sys.argv[1]) / "resultados"; S = RES / "SHA256SUMS"
hay = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(RES.iterdir()) if p.is_file() and p.name[0] != "." and p != S}
if sys.argv[2] == "huellas":
    S.write_text("".join(f"{h}  {n}\n" for n, h in hay.items())); print(len(hay), "archivos")
else:
    guardadas = {l.split("  ")[1]: l.split("  ")[0] for l in S.read_text().splitlines()}
    mal = [n for n, h in guardadas.items() if hay.get(n) != h]; nuevos = sorted(set(hay) - set(guardadas))
    print(f"{len(guardadas)} archivos con huella; distintos o ausentes: {mal or 0}; sin huella: {nuevos or 0}"); sys.exit(bool(mal))
