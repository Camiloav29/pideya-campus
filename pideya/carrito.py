"""Cálculo del total del carrito (semana 6, refactorizado)."""
from pideya.descuentos import aplicar_descuento

UMBRAL_SIN_RECARGO = 15000
RECARGO_PEDIDO_PEQUENO = 2000
DESCUENTO_POR_PERFIL = {"estudiante": 0.05, "docente": 0.03}


def subtotal(items):
    return sum(precio * cantidad for _, precio, cantidad in items)


def total_con_descuento(total, codigo):
    return aplicar_descuento(total, codigo)


def calcular_total(items, codigo="", tipo=None):
    total = subtotal(items)
    total = total_con_descuento(total, codigo)
    total -= total * DESCUENTO_POR_PERFIL.get(tipo, 0)
    if total < UMBRAL_SIN_RECARGO:
        total += RECARGO_PEDIDO_PEQUENO
    return round(total)
