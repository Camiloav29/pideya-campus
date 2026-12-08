from pideya.carrito import calcular_total, subtotal


def test_subtotal_multiplica_precio_por_cantidad():
    assert subtotal([("Café", 3000, 2), ("Empanada", 2500, 1)]) == 8500


def test_total_sin_codigo_ni_perfil():
    assert calcular_total([("Almuerzo", 20000, 1)]) == 20000


def test_total_con_codigo_y_perfil_docente():
    # 20000 - 10 % = 18000; 18000 - 3 % = 17460
    assert calcular_total([("Almuerzo", 20000, 1)], "UNI10", "docente") == 17460


def test_pedido_pequeno_paga_recargo():
    assert calcular_total([("Café", 5000, 1)]) == 7000


def test_justo_en_el_umbral_no_paga_recargo():
    assert calcular_total([("Almuerzo", 15000, 1)]) == 15000
