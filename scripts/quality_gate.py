"""Quality gate del módulo de propinas.

Lee tres evidencias producidas por el pipeline y bloquea (exit 1) si alguna
condición no se cumple:
  - coverage.json      (pytest --cov=pideya --cov-report=json)
  - mutmut_results.txt (mutmut results --all true)
  - radon.json         (radon cc -j pideya/propinas.py)

mutation score = mutantes muertos / (total - equivalentes) x 100
"""
import json
import sys
from pathlib import Path

MODULO = "pideya/propinas.py"
COBERTURA_MINIMA = 80.0
MUTATION_MINIMO = 70.0
COMPLEJIDAD_MAXIMA = 5  # radon rango A (1-5)

# Mutantes revisados a mano que no cambian el comportamiento observable.
EQUIVALENTES: set[str] = set()


def cobertura(ruta):
    datos = json.loads(Path(ruta).read_text())
    return datos["files"][MODULO]["summary"]["percent_covered"]


def mutation_score(ruta):
    lineas = [l.strip() for l in Path(ruta).read_text().splitlines() if "mutmut_" in l]
    total = len(lineas)
    equivalentes = sum(1 for l in lineas if l.split(":")[0] in EQUIVALENTES)
    muertos = sum(1 for l in lineas if l.endswith("killed"))
    score = muertos / (total - equivalentes) * 100
    return muertos, total, equivalentes, score


def complejidad_maxima(ruta):
    bloques = json.loads(Path(ruta).read_text())[MODULO]
    return max(b["complexity"] for b in bloques)


def main(ruta_cov, ruta_mut, ruta_radon):
    cov = cobertura(ruta_cov)
    muertos, total, equiv, score = mutation_score(ruta_mut)
    cc = complejidad_maxima(ruta_radon)
    filas = [
        ("Cobertura de líneas", f"{cov:.2f} %", f">= {COBERTURA_MINIMA:.0f} %", cov >= COBERTURA_MINIMA),
        ("Mutation score", f"{muertos}/({total}-{equiv}) = {score:.2f} %",
         f">= {MUTATION_MINIMO:.0f} %", score >= MUTATION_MINIMO),
        ("Complejidad ciclomática máx.", str(cc), f"<= {COMPLEJIDAD_MAXIMA}", cc <= COMPLEJIDAD_MAXIMA),
    ]
    print(f"Quality gate · {MODULO}")
    print(f"{'Métrica':<30}{'Medido':<28}{'Umbral':<10}Resultado")
    for nombre, medido, umbral, ok in filas:
        print(f"{nombre:<30}{medido:<28}{umbral:<10}{'OK' if ok else 'FALLA'}")
    aprobado = all(f[3] for f in filas)
    print(f"Gate: {'APROBADO' if aprobado else 'BLOQUEADO'}")
    return 0 if aprobado else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
