"""Máquina de estados del pedido (semana 4, Gherkin)."""

TRANSICIONES = {
    "CREADO": {"PAGADO"},
    "PAGADO": {"LISTO"},
    "LISTO": {"ENTREGADO"},
    "ENTREGADO": set(),
}


class TransicionInvalida(ValueError):
    pass


class Pedido:
    def __init__(self):
        self.estado = "CREADO"

    def cambiar_a(self, nuevo):
        if nuevo not in TRANSICIONES[self.estado]:
            raise TransicionInvalida(f"{self.estado} -> {nuevo}")
        self.estado = nuevo
