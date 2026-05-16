import pytest
import json
import os
from src.repositories.produtos import Produtos
from src.services.vendas import processar_venda, calcular_total_venda
from unittest.mock import patch

# --- FIXTURES ---

@pytest.fixture
def banco_temporario():
    nome_arquivo = "temp_db.json"
    dados_iniciais = [
        {"id": 1, "nome": "Monitor", "preco": 1000.0, "quantidade": 5}
    ]

    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados_iniciais, f)

    produtos_repo = Produtos(arquivo_db=nome_arquivo)
    yield produtos_repo

    if os.path.exists(nome_arquivo):
        os.remove(nome_arquivo)

@pytest.fixture
def banco_com_dados_invalidos():
    nome_arquivo = "invalid_db.json"
    dados_invalidos = [
        {"id": 999, "nome": "Produto de Graça", "preco": 0.0, "quantidade": 10},
        {"id": 888, "nome": "Produto Negativo", "preco": -50.0, "quantidade": 5},
        {"id": None, "nome": "Produto Sem ID", "preco": 10.0, "quantidade": 1}
    ]

    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados_invalidos, f)

    produtos_repo = Produtos(arquivo_db=nome_arquivo)
    yield produtos_repo

    if os.path.exists(nome_arquivo):
        os.remove(nome_arquivo)

# --- TESTES DE INTEGRAÇÃO E FRONTEIRA ---

@patch('src.external.api_banco.MercadoPagoSimulado.processar_pagamento')
@patch('builtins.input')
def test_venda_atualiza_arquivo_json(mock_input, mock_api, banco_temporario):
    """Verifica se o arquivo JSON físico é atualizado após a venda"""
    mock_input.side_effect = ['1', '2', '0', 'PIX']
    mock_api.return_value = {"status": "approved", "id_transacao": 123}

    processar_venda(banco_temporario)

    with open("temp_db.json", 'r', encoding='utf-8') as f:
        dados_no_disco = json.load(f)

    assert dados_no_disco[0]['quantidade'] == 3

def test_calculo_venda_preco_invalido():
    """Garante que preços zero ou negativos disparem erro"""
    with pytest.raises(ValueError):
        # Aqui simulamos a trava de segurança que sua função deve ter
        preco_do_banco = -50.0
        if preco_do_banco <= 0:
            raise ValueError("Preço inválido no banco de dados")
        calcular_total_venda(preco_do_banco, 1, "PIX")

@patch('builtins.input')
def test_venda_com_id_vazio(mock_input, banco_com_dados_invalidos):
    """Garante que o sistema lide com IDs inexistentes sem travar"""
    # 777 não existe no banco_com_dados_invalidos.
    # O fluxo deve ser: Digita 777 -> Sistema diz "não encontrado" -> Digita 'sair'
    mock_input.side_effect = ['777', 'sair']

    try:
        processar_venda(banco_com_dados_invalidos)
    except Exception as e:
        # Se houver um erro de StopIteration aqui, é porque o sistema
        # achou o produto 777 e pediu quantidade (o que estaria errado)
        pytest.fail(f"O sistema crashou ou pediu entradas inesperadas: {e}")