"""Estimador del tiempo de entrega con tope de 45 minutos."""

MINUTOS_BASE = 10
MINUTOS_POR_PLATO = 3
MAXIMO_MINUTOS = 45


def estimar_minutos(items, hora_pico=False):
    platos = sum(cantidad for _, cantidad in items)
    minutos = MINUTOS_BASE + platos * MINUTOS_POR_PLATO
    if hora_pico:
        minutos = minutos + 5
    return min(minutos, MAXIMO_MINUTOS)
