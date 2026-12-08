"""Propina voluntaria por porcentaje (tema libre del Parcial 3)."""

BASE_PORCENTAJE = 100
MULTIPLO_REDONDEO = 100
PORCENTAJE_MINIMO = 0
PORCENTAJE_MAXIMO = 20


class PropinaInvalida(ValueError):
    """El porcentaje de propina no está permitido por la regla de negocio."""


def _validar_porcentaje(porcentaje: int) -> None:
    es_entero = type(porcentaje) is int  # excluye float y bool
    if not es_entero or not PORCENTAJE_MINIMO <= porcentaje <= PORCENTAJE_MAXIMO:
        raise PropinaInvalida(porcentaje)


def _redondear_hacia_arriba(numerador: int, denominador: int, multiplo: int) -> int:
    """Techo de numerador / denominador al múltiplo indicado, solo con enteros."""
    return -(-numerador // (denominador * multiplo)) * multiplo


def calcular_propina(subtotal: int, porcentaje: int) -> int:
    """Devuelve la propina en pesos enteros sobre el subtotal de los platos.

    El porcentaje es un entero entre 0 y 20; la propina se redondea
    hacia arriba al múltiplo de 100 pesos.
    """
    _validar_porcentaje(porcentaje)
    return _redondear_hacia_arriba(subtotal * porcentaje, BASE_PORCENTAJE, MULTIPLO_REDONDEO)
