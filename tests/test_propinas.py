from pideya.propinas import calcular_propina


def test_hu01_propina_del_10_por_ciento_sobre_almuerzo():
    assert calcular_propina(20000, 10) == 2000
