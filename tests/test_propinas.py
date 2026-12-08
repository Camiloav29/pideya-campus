import pytest

from pideya.propinas import calcular_propina


@pytest.mark.parametrize("subtotal, porcentaje, esperado", [
    (20000, 10, 2000),  # HU-01 feliz
    (12345, 10, 1300),  # HU-02 límite: 1234,5 se redondea hacia arriba
])
def test_calcular_propina(subtotal, porcentaje, esperado):
    assert calcular_propina(subtotal, porcentaje) == esperado
