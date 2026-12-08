"""Propina voluntaria por porcentaje (tema libre del Parcial 3)."""

BASE_PORCENTAJE = 100


def calcular_propina(subtotal: int, porcentaje: int) -> int:
    """Devuelve la propina en pesos enteros sobre el subtotal de los platos."""
    return -(-subtotal * porcentaje // 10000) * 100
