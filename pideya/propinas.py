"""Propina voluntaria por porcentaje (tema libre del Parcial 3)."""

BASE_PORCENTAJE = 100
MULTIPLO_REDONDEO = 100


class PropinaInvalida(ValueError):
    pass


def _redondear_hacia_arriba(numerador: int, denominador: int, multiplo: int) -> int:
    """Techo de numerador / denominador al múltiplo indicado, solo con enteros."""
    return -(-numerador // (denominador * multiplo)) * multiplo


def calcular_propina(subtotal: int, porcentaje: int) -> int:
    """Devuelve la propina en pesos enteros sobre el subtotal de los platos.

    La propina se redondea hacia arriba al múltiplo de 100 pesos.
    """
    if type(porcentaje) is not int or porcentaje < 0 or porcentaje > 20:
        raise PropinaInvalida(porcentaje)
    return _redondear_hacia_arriba(subtotal * porcentaje, BASE_PORCENTAJE, MULTIPLO_REDONDEO)
