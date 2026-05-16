from src.repositories.produtos import Produtos
from src.services.vendas import processar_venda

def exibir_menu():
    print("1. Iniciar Nova Venda")
    print("2. Cadastrar Novo Produto")
    print("3. Consultar Produto")
    print("4. Atualizar Estoque (Entrada/Saída)")
    print("5. Sair do Sistema")

def main():
    banco = Produtos("src/repositories/produtos_db.json")
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1 - 5): ")

        if opcao == "1":
            try:
                processar_venda(banco)
            except ValueError as e:
                print(f"\nErro: {e}")

        elif opcao == "2":
            print("\n--- CADASTRO DE PRODUTO ---")
            try:
                id_novo = int(input("Digite o ID do produto: "))
                nome_novo = input("Digite o nome do produto: ")
                preco_novo = float(input("Digite o preço do produto: "))
                quantidade_nova = int(input("Digite a quantidade: "))

                sucesso = banco.cadastrar_produto(id_novo, nome_novo, preco_novo, quantidade_nova)

                if sucesso:
                    print(f"\n[SUCESSO] Produto '{nome_novo}' cadastrado com sucesso!")
                else:
                    print(f"\n[ERRO] Não foi possível cadastrar o produto!")
            except ValueError:
                print("\n[ERRO] Verifique se os dados foram inseridos corretamente.")
        
        elif opcao == "3":
            print("\n--- CONSULTA DE PRODUTO ---")
            try:
                id_busca = int(input("Digite o ID do produto: "))
                produto = banco.buscar_produto(id_busca)

                if produto:
                    print(f"\n[INFO] Produto: ")
                    print(f"ID: {produto['id']}")
                    print(f"Nome: {produto['nome']}")
                    print(f"Preço: {produto['preco']:.2f}")
                    print(f"Quantidade: {produto['quantidade']}")
                else:
                    print("[AVISO] Produto não encontrado.")
            except ValueError:
                print("[ERRO] Digite um número inteiro para o ID.")

        elif opcao == "4":
            print("\n--- ATUALIZAÇÃO DE ESTOQUE ---")
            operacao = input("Deseja Adicionar ou Retirar estoque? (A/R): ")
            if operacao.lower() == "a":
                try:
                    id_estoque = int(input("Digite o ID do produto: "))
                    quantidade_adicionar = int(input("Digite a quantidade a ser adicionada: "))
                    
                    sucesso = banco.adicionar_estoque(id_estoque, quantidade_adicionar)
                    if sucesso:
                        print(f"[SUCESSO] Estoque do produto ID {id_estoque} atualizado!")
                    else:
                        print("[AVISO] Estoque não atualizado. Verifique se o produto existe.")
                except ValueError:
                    print("[ERRO] Digite números inteiros válidos.")
            elif operacao.lower() == "r":
                try:
                    id_estoque = int(input("Digite o ID do produto: "))
                    quantidade_retirar = int(input("Digite a quantidade a ser retirada: "))
                    
                    sucesso = banco.subtrair_estoque(id_estoque, quantidade_retirar)
                    if sucesso:
                        print(f"[SUCESSO] Estoque do produto ID {id_estoque} atualizado!")
                    else:
                        print("[AVISO] Estoque não atualizado. Verifique se o produto existe e se há saldo suficiente.")
                except ValueError:
                    print("[ERRO] Digite números inteiros válidos.")
            else:
                print("[AVISO] Operação inválida!")

        elif opcao == "5":
            print("\n[INFO] Encerrando sistema. Obrigado!")
            break
        else:
            print("[ERRO] Opção inválida! Digite um número entre 1 e 5.")

if __name__ == "__main__":
    main()       