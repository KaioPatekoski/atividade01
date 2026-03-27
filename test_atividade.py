from main import calcular_total, validar_pedido

def test_calcular_total():
    assert calcular_total(2, 3) == 6

def test_validar_pedido_valido():
    assert validar_pedido("cafe", 1, 5) == True