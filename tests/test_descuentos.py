import pytest

from pideya.descuentos import CodigoInvalido, aplicar_descuento


@pytest.mark.parametrize("subtotal, codigo, esperado", [
    (10000, "UNI10", 9000),
    (20000, "UNI10", 18000),
    (0, "UNI10", 0),
    (20000, "", 20000),
    (5000, "CAFE2000", 3000),
    (1500, "CAFE2000", 0),
])
def test_aplicar_descuento(subtotal, codigo, esperado):
    assert aplicar_descuento(subtotal, codigo) == esperado


def test_codigo_desconocido_lanza_excepcion():
    with pytest.raises(CodigoInvalido):
        aplicar_descuento(10000, "MIERCOLES15")
