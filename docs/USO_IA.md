# Registro de uso de inteligencia artificial

Sección 9 del enunciado: el estudiante documenta qué generó la IA, qué revisó y qué rechazó.
Herramienta: Claude (Anthropic). Los commits generados con ayuda de la IA llevan la línea
`Co-Authored-By: Claude`.

## Qué generó la IA
| Elemento | Archivo |
|---|---|
| Reconstrucción del código base desde la presentación del docente | `pideya/descuentos.py`, `carrito.py`, `tiempo.py`, `pedido.py`, `tests/` |
| Historias HU-01 a HU-04 en Gherkin | `features/propinas.feature` |
| Pruebas y código de propinas en ciclos rojo, verde y refactor | `tests/test_propinas.py`, `pideya/propinas.py` |
| Pipeline con matriz, quality gate y SBOM | `.github/workflows/ci.yml`, `scripts/quality_gate.py` |
| Borradores del documento y de la presentación | entregables del parcial |

## Alternativas que se consideraron y se descartaron
| Alternativa | Por qué se descartó |
|---|---|
| Calcular la propina sobre el total con descuento | La propina reconoce el servicio del consumo, no debe bajar por un código promocional; se usa el subtotal. |
| Redondear al múltiplo de 50 pesos | Se eligió 100 pesos para simplificar el cobro en caja en la hora pico. |
| Usar `float` para el porcentaje | Los errores de punto flotante contradicen la regla del curso de trabajar en pesos enteros. |
| Prueba roja del ciclo 3 con `PropinaInvalida` desde el inicio | Habría fallado por un `ImportError`, no por la regla; se escribió con `ValueError` para que fallara con `DID NOT RAISE`. |
| Marcar como equivalente el mutante que cambia el argumento del error | No es equivalente: la interfaz necesita el porcentaje rechazado; se escribió una prueba que lo mata. |

## Revisión del estudiante (completar por Camilo)
- [ ] Ejecuté `pytest` y el quality gate en mi máquina y obtuve los mismos resultados.
- [ ] Leí cada commit `rojo`, `verde` y `refactor` y puedo explicar por qué falla o pasa.
- [ ] Revisé la regla de negocio (0 a 20 %, redondeo a 100, sobre el subtotal) y la acepto o la ajusté.
- [ ] Cambios o rechazos propios: ______________________________________
