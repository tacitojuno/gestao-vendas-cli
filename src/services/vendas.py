from src.external.api_banco import MercadoPagoSimulado

def calcular_total_venda(preco, quantidade, desconto, juros, forma_de_pagamento):

    if quantidade <= 0:
        return "A quantidade deve ser maior que zero!"
    
    if forma_de_pagamento == "PIX":
        desconto += 0.05
    elif forma_de_pagamento == "Cartão de Crédito":
        juros += 0.05
    elif forma_de_pagamento == "Dinheiro":
        desconto += 0.10
    else:
        return "Forma de pagamento inválida."
    
    if desconto > 0 and juros > 0:
        return "Um produto não pode ter desconto e juros ao mesmo tempo."
    
    valor_total = preco * quantidade
    valor_desconto = valor_total * desconto
    valor_juros = valor_total * juros
    valor_final = valor_total - valor_desconto + valor_juros
    return valor_final

def processar_venda(banco):
    print("=== SISTEMA DE VENDAS ===")

    id_digitado = input("Digite o ID do produto: ")
    if id_digitado.lower() == 'sair':
        return

    id_produto = int(id_digitado)
    
    produto = banco.buscar_produto(id_produto)
    if produto is None:
        print("Produto não encontrado")
        return
    
    if produto["preco"] <= 0:
        raise ValueError("Produto sem valor no Estoque!")

    quantidade = int(input("Digite a quantidade: "))
    desconto = float(input("Digite o desconto: "))
    forma_pagamento = input("Digite a forma de pagamento: ")

    valor_final = calcular_total_venda(produto["preco"], quantidade, desconto, 0.0, forma_pagamento)

    if type(valor_final) == str:
        raise ValueError(valor_final)

    api = MercadoPagoSimulado()
    resposta = api.processar_pagamento(valor_final, forma_pagamento)

    if resposta["status"] == "approved":
        print("Pagamento aprovado! ID da Transação: ", resposta["id_transacao"])
        banco.subtrair_estoque(id_produto, quantidade)
    else:
        print("Pagamento não aprovado.")
        
    
    