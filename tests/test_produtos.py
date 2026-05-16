from src.repositories.produtos import Produtos
import os
import json

def test_cadastrar_produto():
    nome_temporario = "banco_cadastro.json"
    dados_iniciais = []

    with open(nome_temporario, 'w', encoding="utf-8") as f:
        json.dump(dados_iniciais, f)

    banco = Produtos(nome_temporario)
    resultado = banco.cadastrar_produto(104, "Fone Bluetooh", 150.0, 10)

    assert resultado == True
    assert banco.buscar_produto(104) == {"id": 104, "nome": "Fone Bluetooh", "preco": 150.0, "quantidade": 10}
    
    if os.path.exists(nome_temporario):
        os.remove(nome_temporario)

def test_cadastrar_produto_entradas_invalidas():
    nome_temporario = "banco_cadastro_invalido.json"
    dados_inciais = []

    with open(nome_temporario, 'w', encoding="utf-8") as f:
        json.dump(dados_inciais, f)

    banco = Produtos(nome_temporario)
    
    resultado_preco_invalido = banco.cadastrar_produto(105, "Camiseta", -10, 10)
    assert resultado_preco_invalido == False

    resultado_quantidade_invalido = banco.cadastrar_produto(105, "Camiseta", 10, -10)
    assert resultado_quantidade_invalido == False

    if os.path.exists(nome_temporario):
        os.remove(nome_temporario)

def test_buscar_produto():
    banco = Produtos("src/repositories/produtos_db.json")

    produto = banco.buscar_produto(101)
    assert produto["nome"] == "Teclado Mecânico"

def test_buscar_produto_inexistente():
    banco = Produtos("src/repositories/produtos_db.json")

    produto = banco.buscar_produto(999)
    assert produto is None

def test_subtrair_estoque():
    nome_temporario = "banco_teste.json"
    dados_falsos = [{"id": 1, "nome":"Produto Teste", "preco": 10.0, "quantidade": 5}]

    banco = Produtos(nome_temporario)
    banco.salvar_dados(dados_falsos)

    resultado = banco.subtrair_estoque(1, 2)

    assert resultado == True
    assert banco.buscar_produto(1) == {"id": 1, "nome":"Produto Teste", "preco": 10.0, "quantidade": 3}
    
    if os.path.exists(nome_temporario):
        os.remove(nome_temporario)

def test_subtrair_estoque_insuficiente():
    nome_temporario = "banco_subtrair_negativo.json"
    dados_falsos = [{"id": 1, "nome": "Teste", "preco": 10.0, "quantidade": 5}]

    with open("banco_subtrair_negativo.json", 'w', encoding="utf-8") as f:
        json.dump(dados_falsos, f)
        
    banco = Produtos(nome_temporario)
    resultado = banco.subtrair_estoque(1, 10)
    
    assert resultado == False
    assert banco.buscar_produto(1)["quantidade"] == 5

    if os.path.exists(nome_temporario):
        os.remove(nome_temporario)

def test_adicionar_estoque():
    nome_temporario = "banco_teste.json"
    dados_falsos = [{"id": 1, "nome":"Produto Teste", "preco": 10.0, "quantidade": 5}]

    banco = Produtos(nome_temporario)
    banco.salvar_dados(dados_falsos)

    resultado = banco.adicionar_estoque(1, 2)

    assert resultado == True
    assert banco.buscar_produto(1) == {"id": 1, "nome":"Produto Teste", "preco": 10.0, "quantidade": 7}
    
    if os.path.exists(nome_temporario):
        os.remove(nome_temporario)

def test_adicionar_estoque_insuficiente():
    nome_temporario = "banco_adicao_negativo.json"
    dados_falsos = [{"id": 1, "nome": "Teste", "preco": 10.0, "quantidade": 5}]

    with open("banco_adicao_negativo.json", 'w', encoding="utf-8") as f:
        json.dump(dados_falsos, f)
        
    banco = Produtos(nome_temporario)
    resultado = banco.adicionar_estoque(1, -10)
    
    assert resultado == False
    assert banco.buscar_produto(1)["quantidade"] == 5

    if os.path.exists(nome_temporario):
        os.remove(nome_temporario)
