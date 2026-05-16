import json

class Produtos:

    def __init__(self, arquivo_db):
        self.arquivo_db = arquivo_db

    def carregar_dados(self):
        with open(self.arquivo_db, 'r', encoding='utf-8') as arquivo:
            try:
                dados = json.load(arquivo)
            except json.JSONDecodeError:
                dados = []
        return dados

    def salvar_dados(self, dados):
        with open(self.arquivo_db, 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4)

    def cadastrar_produto(self, id_produto, nome, preco, quantidade):
        dados = self.carregar_dados()

        if quantidade < 0 or preco < 0:
            return False

        for produto in dados:
            if produto.get("id") == id_produto:
                return False

        novo_produto = {
            "id" : id_produto,
            "nome" : nome,
            "preco" : float(preco),
            "quantidade" : int(quantidade)
        }
        
        dados.append(novo_produto)
        self.salvar_dados(dados)
        return True

    def buscar_produto(self, id_produto):
        dados = self.carregar_dados()
        for produto in dados:
            if produto.get("id") == id_produto:
                return produto
        return None

    def subtrair_estoque(self, id_produto, quantidade_vendida):
        dados = self.carregar_dados()
        for produto in dados:
            if produto.get("id") == id_produto:
                if quantidade_vendida > produto["quantidade"]:
                    return False
                produto["quantidade"] -= quantidade_vendida
                self.salvar_dados(dados)
                return True
        return False

    def adicionar_estoque(self, id_produto, quantidade_adicionada):
        dados = self.carregar_dados()
        for produto in dados:
            if produto.get("id") == id_produto:
                if quantidade_adicionada <= 0:
                    return False
                produto["quantidade"] += quantidade_adicionada
                self.salvar_dados(dados)
                return True
        return False