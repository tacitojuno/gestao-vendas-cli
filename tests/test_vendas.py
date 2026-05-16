import pytest
from src.services.vendas import calcular_total_venda

@pytest.mark.parametrize("preco, quantidade, desconto, juros, forma_de_pagamento, resultado_esperado", [
    (100, 2, 0.0, 0.0, "PIX", 190.0),  # Desconto de 5% + Desconto de 10%
    (100, 2, 0.0, 0.0, "Cartão de Crédito", 210.0),  # Juros de 5%
    (100, 2, 0.0, 0.0, "Dinheiro", 180.0),  # Desconto de 10%
    (100, 2, 0.10, 0.05, "PIX", "Um produto não pode ter desconto e juros ao mesmo tempo."),  # Desconto e juros ao mesmo tempo
    (100, 2, 0.0, 0.0, "Boleto", "Forma de pagamento inválida."),  # Forma de pagamento inválida
    (100, -1, 0.0, 0.0, "PIX", "A quantidade deve ser maior que zero!"), # A quantidade deve ser maior que zero!
    (100, 0, 0.0, 0.0, "PIX", "A quantidade deve ser maior que zero!") # A quantidade deve ser maior que zero!
])

def test_calcular_total_venda(preco, quantidade, desconto, juros, forma_de_pagamento, resultado_esperado):
    resultado = calcular_total_venda(preco, quantidade, desconto, juros, forma_de_pagamento)
    assert resultado == resultado_esperado