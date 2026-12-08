from pideya.tiempo import estimar_minutos


def test_dos_platos_sin_hora_pico():
    assert estimar_minutos([("Almuerzo", 2)]) == 16


def test_dos_platos_en_hora_pico():
    assert estimar_minutos([("Almuerzo", 2)], hora_pico=True) == 21


def test_veinte_platos_llegan_al_tope():
    assert estimar_minutos([("Almuerzo", 20)]) == 45
