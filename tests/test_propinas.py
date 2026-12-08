import pytest

from pideya.propinas import calcular_propina


@pytest.mark.parametrize("subtotal, porcentaje, esperado", [
    (20000, 10, 2000),  # HU-01 feliz
])
def test_calcular_propina(subtotal, porcentaje, esperado):
    assert calcular_propina(subtotal, porcentaje) == esperado
