# language: es
Característica: Propina voluntaria en el pedido de PideYa Campus
  Como cliente de Cafetería Central
  Quiero agregar una propina voluntaria por porcentaje a mi pedido
  Para reconocer el servicio sin tener que calcularla a mano en la hora pico

  Reglas de negocio (acordadas con Marta Rojas, gerente):
    - La propina es voluntaria: por defecto es 0 %.
    - Se calcula sobre el subtotal de los platos (antes de descuentos y recargo).
    - El porcentaje es un número entero entre 0 y 20, ambos incluidos.
    - La propina se redondea hacia arriba al múltiplo de 100 pesos más cercano.
    - Todos los valores se manejan en pesos enteros.

  # HU-01 · Propina por porcentaje
  Escenario: HU-01 Feliz · propina del 10 % sobre un almuerzo
    Dado un pedido con subtotal de 20000 pesos
    Cuando el cliente elige una propina del 10 %
    Entonces la propina es de 2000 pesos

  # HU-02 · Redondeo de la propina
  Escenario: HU-02 Límite · la propina se redondea hacia arriba a 100 pesos
    Dado un pedido con subtotal de 12345 pesos
    Cuando el cliente elige una propina del 10 %
    Entonces la propina es de 1300 pesos

  Esquema del escenario: HU-02 Límite · fronteras del rango permitido
    Dado un pedido con subtotal de <subtotal> pesos
    Cuando el cliente elige una propina del <porcentaje> %
    Entonces la propina es de <propina> pesos

    Ejemplos:
      | subtotal | porcentaje | propina |
      | 20000    | 0          | 0       |
      | 20000    | 20         | 4000    |
      | 15000    | 10         | 1500    |
      | 0        | 10         | 0       |

  # HU-03 · Porcentaje no permitido
  Esquema del escenario: HU-03 Error · el sistema rechaza un porcentaje no permitido
    Dado un pedido con subtotal de 20000 pesos
    Cuando el cliente elige una propina del <porcentaje> %
    Entonces el sistema rechaza la propina con el error PropinaInvalida

    Ejemplos:
      | porcentaje |
      | 21         |
      | -5         |
      | 10.5       |

  # HU-04 · Total a pagar con propina
  Escenario: HU-04 Feliz · el total incluye descuento, perfil y propina
    Dado un almuerzo de 20000 pesos con el código UNI10 y perfil docente
    Cuando el cliente elige una propina del 10 %
    Entonces el total a pagar es de 19460 pesos
    # 17460 del total del carrito + 2000 de propina sobre el subtotal

  Escenario: HU-04 Límite · la propina por defecto no cambia el total
    Dado un pedido pequeño de 5000 pesos sin código ni perfil
    Cuando el cliente no elige propina
    Entonces el total a pagar es de 7000 pesos
