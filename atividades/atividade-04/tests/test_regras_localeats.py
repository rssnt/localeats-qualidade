from src.regras_localeats import pedido_atingiu_valor_minimo

# Responsável: Rafael de Souza Santos
def test_pedido_atinge_valor_minimo():
    assert pedido_atingiu_valor_minimo(30) is True


# Responsável: Rafael de Souza Santos
def test_pedido_abaixo_valor_minimo():
    assert pedido_atingiu_valor_minimo(29) is False
