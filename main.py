from models.produto import Produto
from services.produto_service import ProdutoService
from services.venda_service import VendaService

class SistemaEstoque:
    def __init__(self):
        self.produto_service = ProdutoService()
        self.venda_service = VendaService()
    
    def exibir_menu(self):
        print("\n" + "="*50)
        print("SISTEMA DE GERENCIAMENTO DE ESTOQUE")
        print("="*50)
        print("1. Cadastrar novo produto")
        print("2. Listar todos os produtos")
        print("3. Buscar produto por ID")
        print("4. Atualizar produto")
        print("5. Remover produto")
        print("6. Registrar venda")
        print("7. Listar vendas")
        print("8. Relatório de estoque")
        print("0. Sair")
        print("="*50)
    
    def cadastrar_produto(self):
        print("\n--- CADASTRAR PRODUTO ---")
        nome = input("Nome do produto: ")
        descricao = input("Descrição: ")
        
        try:
            quantidade = int(input("Quantidade inicial: "))
            preco = float(input("Preço unitário: R$ "))
        except ValueError:
            print("Erro: Quantidade e preço devem ser números válidos!")
            return
        
        produto = Produto(nome=nome, descricao=descricao, quantidade=quantidade, preco=preco)
        produto_cadastrado = self.produto_service.criar_produto(produto)
        print(f"Produto cadastrado com sucesso! ID: {produto_cadastrado.id}")
    
    def listar_produtos(self):
        print("\n--- LISTA DE PRODUTOS ---")
        produtos = self.produto_service.listar_produtos()
        
        if not produtos:
            print("Nenhum produto cadastrado.")
            return
        
        total_estoque = 0
        for produto in produtos:
            print(produto)
            total_estoque += produto.calcular_valor_total_estoque()
        
        print(f"\nValor total em estoque: R${total_estoque:.2f}")
    
    def buscar_produto(self):
        try:
            produto_id = int(input("ID do produto: "))
        except ValueError:
            print("ID deve ser um número inteiro!")
            return
        
        produto = self.produto_service.buscar_produto_por_id(produto_id)
        
        if produto:
            print("\n--- PRODUTO ENCONTRADO ---")
            print(f"ID: {produto.id}")
            print(f"Nome: {produto.nome}")
            print(f"Descrição: {produto.descricao}")
            print(f"Quantidade: {produto.quantidade}")
            print(f"Preço: R${produto.preco:.2f}")
            print(f"Valor total: R${produto.calcular_valor_total_estoque():.2f}")
        else:
            print("Produto não encontrado!")
    
    def atualizar_produto(self):
        try:
            produto_id = int(input("ID do produto a atualizar: "))
        except ValueError:
            print("ID deve ser um número inteiro!")
            return
        
        produto = self.produto_service.buscar_produto_por_id(produto_id)
        
        if not produto:
            print("Produto não encontrado!")
            return
        
        print(f"\nAtualizando produto: {produto.nome}")
        produto.nome = input(f"Nome [{produto.nome}]: ") or produto.nome
        produto.descricao = input(f"Descrição [{produto.descricao}]: ") or produto.descricao
        
        try:
            nova_quantidade = input(f"Quantidade [{produto.quantidade}]: ")
            if nova_quantidade:
                produto.quantidade = int(nova_quantidade)
            
            novo_preco = input(f"Preço [R${produto.preco:.2f}]: ")
            if novo_preco:
                produto.preco = float(novo_preco)
        except ValueError:
            print("Erro: Quantidade e preço devem ser números válidos!")
            return
        
        if self.produto_service.atualizar_produto(produto):
            print("Produto atualizado com sucesso!")
        else:
            print("Erro ao atualizar produto!")
    
    def remover_produto(self):
        try:
            produto_id = int(input("ID do produto a remover: "))
        except ValueError:
            print("ID deve ser um número inteiro!")
            return
        
        confirmacao = input(f"Tem certeza que deseja remover o produto {produto_id}? (s/n): ")
        if confirmacao.lower() == 's':
            if self.produto_service.remover_produto(produto_id):
                print("Produto removido com sucesso!")
            else:
                print("Produto não encontrado!")
    
    def registrar_venda(self):
        print("\n--- REGISTRAR VENDA ---")
        
        try:
            produto_id = int(input("ID do produto: "))
            quantidade = int(input("Quantidade vendida: "))
        except ValueError:
            print("Erro: ID e quantidade devem ser números inteiros!")
            return
        
        resultado = self.venda_service.registrar_venda(produto_id, quantidade)
        
        if isinstance(resultado, str):
            print(f"Erro: {resultado}")
        else:
            print(f"\nVenda registrada com sucesso!")
            print(f"ID Venda: {resultado.id}")
            print(f"Valor total: R${resultado.valor_total:.2f}")
    
    def listar_vendas(self):
        print("\n--- HISTÓRICO DE VENDAS ---")
        vendas = self.venda_service.listar_vendas()
        
        if not vendas:
            print("Nenhuma venda registrada.")
            return
        
        total_vendas = 0
        for venda in vendas:
            print(f"Venda #{venda.id}: {venda.nome_produto}")
            print(f"  Quantidade: {venda.quantidade_vendida}")
            print(f"  Valor: R${venda.valor_total:.2f}")
            print(f"  Data: {venda.data_venda.strftime('%d/%m/%Y %H:%M')}")
            print("-" * 30)
            total_vendas += venda.valor_total
        
        print(f"\nTotal em vendas: R${total_vendas:.2f}")
    
    def relatorio_estoque(self):
        print("\n--- RELATÓRIO DE ESTOQUE ---")
        produtos = self.produto_service.listar_produtos()
        
        if not produtos:
            print("Nenhum produto cadastrado.")
            return
        
        print(f"{'ID':<5} {'NOME':<20} {'ESTOQUE':<10} {'PREÇO':<10} {'VALOR TOTAL':<15}")
        print("-" * 60)
        
        total_valor = 0
        produtos_baixo_estoque = []
        
        for produto in produtos:
            valor_total = produto.calcular_valor_total_estoque()
            total_valor += valor_total
            
            print(f"{produto.id:<5} {produto.nome:<20} {produto.quantidade:<10} "
                  f"R${produto.preco:<9.2f} R${valor_total:<14.2f}")
            
            if produto.quantidade < 10:
                produtos_baixo_estoque.append(produto)
        
        print("-" * 60)
        print(f"VALOR TOTAL EM ESTOQUE: R${total_valor:.2f}")
        
        if produtos_baixo_estoque:
            print("\n⚠️  PRODUTOS COM ESTOQUE BAIXO (<10 unidades):")
            for produto in produtos_baixo_estoque:
                print(f"  • {produto.nome}: {produto.quantidade} unidades")
    
    def executar(self):
        while True:
            self.exibir_menu()
            
            try:
                opcao = int(input("\nEscolha uma opção: "))
            except ValueError:
                print("Opção inválida! Digite um número.")
                continue
            
            if opcao == 0:
                print("Saindo do sistema...")
                break
            elif opcao == 1:
                self.cadastrar_produto()
            elif opcao == 2:
                self.listar_produtos()
            elif opcao == 3:
                self.buscar_produto()
            elif opcao == 4:
                self.atualizar_produto()
            elif opcao == 5:
                self.remover_produto()
            elif opcao == 6:
                self.registrar_venda()
            elif opcao == 7:
                self.listar_vendas()
            elif opcao == 8:
                self.relatorio_estoque()
            else:
                print("Opção inválida!")

if __name__ == "__main__":
    sistema = SistemaEstoque()
    sistema.executar()