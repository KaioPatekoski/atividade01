def calcular_total(qtd, valor_uni):
    return qtd * valor_uni


def validar_pedido(item, qtd, valor_uni):
    if item != "" and qtd > 0 and valor_uni > 0:
        return True
    else:
        return False