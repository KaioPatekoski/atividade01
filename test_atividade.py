from main import calcular_total, validar_pedido

def test_calcular_total():
    assert calcular_total(2, 3) == 6

def test_validar_pedido_valido():
    assert validar_pedido("cafe", 1, 5) == True

def test_validar_pedido_item_vazio():
    assert validar_pedido("", 1, 5) == False #item vazio

def test_validar_pedido_valor_zero():
    assert validar_pedido("cafe", 0, 1) == False #qtd vazio

def test_erro_proposital():
    assert calcular_total(2, 2) == 5 #falha proposital