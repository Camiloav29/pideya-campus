# PideYa Campus · Propinas (Parcial 3, Calidad del Software)

Extensión de PideYa Campus con **propina voluntaria por porcentaje** para Cafetería Central.
Autor: Camilo Cortes · Calidad del Software (1527) · Politécnico Internacional.

## Regla de negocio
- Propina voluntaria, 0 % por defecto, sobre el **subtotal de los platos**.
- Porcentaje **entero entre 0 y 20**; fuera de ese rango o no entero lanza `PropinaInvalida`.
- Se **redondea hacia arriba al múltiplo de 100 pesos**. Todo en pesos enteros.

## Estructura
```
pideya/            reglas de negocio (descuentos, carrito, tiempo, pedido, propinas)
tests/             suite pytest (33 pruebas)
features/          historias HU-01 a HU-04 en Gherkin
scripts/           quality_gate.py
docs/evidencias/   salidas de pytest, cobertura, mutmut, radon y quality gate
docs/USO_IA.md     registro de uso de inteligencia artificial
sbom.json          SBOM CycloneDX 1.6
```

## Cómo ejecutar
```bash
pip install -r requirements-calidad.txt
pytest -q --cov=pideya --cov-fail-under=80
mutmut run && mutmut results --all true > mutmut_results.txt
pytest -q --cov=pideya --cov-report=json
radon cc -s -j pideya/propinas.py > radon.json
python scripts/quality_gate.py coverage.json mutmut_results.txt radon.json
```

## Resultados medidos (módulo `pideya/propinas.py`)
| Métrica | Medido | Umbral | Resultado |
|---|---|---|---|
| Cobertura de líneas | 100 % | ≥ 80 % | OK |
| Mutation score | 22 / (22 − 0) × 100 = 100 % (primera corrida: 21/22 = 95,45 %) | ≥ 70 % | OK |
| Complejidad ciclomática máx. (radon) | 3 (A) | ≤ 5 | OK |

## Historial TDD
Los commits llevan el prefijo de la fase: `rojo(...)`, `verde(...)`, `refactor(...)`.
Los commits `prueba(...)` agregan casos de frontera que pasan de inmediato o matan mutantes.
Ver `git log --oneline`.
