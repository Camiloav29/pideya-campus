import pytest

from pideya.carrito import calcular_total_con_propina
from pideya.propinas import PropinaInvalida, calcular_propina


@pytest.mark.parametrize("subtotal, porcentaje, esperado", [
    (20000, 10, 2000),  # HU-01 feliz
    (12345, 10, 1300),  # HU-02 límite: 1234,5 se redondea hacia arriba
    (20000, 0, 0),      # HU-02 frontera inferior del rango
    (20000, 20, 4000),  # HU-02 frontera superior del rango
    (15000, 10, 1500),  # HU-02 múltiplo exacto: no sube a 1600
    (0, 10, 0),         # HU-02 subtotal vacío
    (101, 1, 100),      # HU-02 1,01 pesos sube a 100
])
def test_calcular_propina(subtotal, porcentaje, esperado):
    assert calcular_propina(subtotal, porcentaje) == esperado


@pytest.mark.parametrize("porcentaje", [21, -5, 10.5])
def test_hu03_porcentaje_no_permitido_se_rechaza(porcentaje):
    with pytest.raises(PropinaInvalida):
        calcular_propina(20000, porcentaje)


def test_hu04_total_incluye_descuento_perfil_y_propina():
    items = [("Almuerzo", 20000, 1)]
    assert calcular_total_con_propina(items, "UNI10", "docente", 10) == 19460


def test_hu04_propina_por_defecto_no_cambia_el_total():
    assert calcular_total_con_propina([("Café", 5000, 1)]) == 7000


def test_hu04_porcentaje_invalido_no_produce_total():
    with pytest.raises(PropinaInvalida):
        calcular_total_con_propina([("Almuerzo", 20000, 1)], porcentaje=25)


def test_hu03_el_error_informa_el_porcentaje_rechazado():
    # Mata al mutante sobreviviente x__validar_porcentaje__mutmut_9
    with pytest.raises(PropinaInvalida) as error:
        calcular_propina(20000, 25)
    assert error.value.args == (25,)
