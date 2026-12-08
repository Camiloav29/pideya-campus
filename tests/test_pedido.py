import pytest

from pideya.pedido import Pedido, TransicionInvalida


def test_pedido_nace_creado():
    assert Pedido().estado == "CREADO"


def test_flujo_completo_hasta_entregado():
    p = Pedido()
    for estado in ("PAGADO", "LISTO", "ENTREGADO"):
        p.cambiar_a(estado)
    assert p.estado == "ENTREGADO"


def test_no_se_puede_entregar_sin_pagar():
    p = Pedido()
    with pytest.raises(TransicionInvalida):
        p.cambiar_a("ENTREGADO")
    assert p.estado == "CREADO"


def test_entregado_es_estado_final():
    p = Pedido()
    for estado in ("PAGADO", "LISTO", "ENTREGADO"):
        p.cambiar_a(estado)
    with pytest.raises(TransicionInvalida):
        p.cambiar_a("CREADO")
