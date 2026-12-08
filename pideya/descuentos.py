"""Reglas de código promocional (semana 5, TDD verde)."""


class CodigoInvalido(ValueError):
    pass


# Tabla de datos: cada regla nació de una prueba en rojo.
CODIGOS = {
    "UNI10": ("porcentaje", 10),
    "CAFE2000": ("fijo", 2000),
}


def aplicar_descuento(subtotal, codigo):
    if codigo == "":
        return subtotal
    if codigo not in CODIGOS:
        raise CodigoInvalido(codigo)
    tipo, valor = CODIGOS[codigo]
    if tipo == "porcentaje":
        return subtotal - subtotal * valor // 100
    return max(subtotal - valor, 0)
