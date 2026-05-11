# ============================================================
# PARTE 3: LOJA DE ELETRÔNICOS - CLASSES PRODUTO E VENDA
# ============================================================
# Este arquivo define as classes necessárias para gerenciar
# produtos e vendas em uma loja de eletrônicos.

class Produto:
    """
    Classe que representa um Produto na loja.
    
    Atributos:
        nome (str): O nome do produto
        preco (float): O preço unitário do produto em reais
        estoque (int): A quantidade disponível em estoque
    """
    
    def __init__(self, nome, preco, estoque):
        """
        Método construtor que inicializa um novo produto.
        
        Args:
            nome (str): O nome do produto
            preco (float): O preço unitário
            estoque (int): Quantidade em estoque
        """
        # Armazena o nome do produto
        self.nome = nome
        
        # Armazena o preço do produto
        self.preco = preco
        
        # Armazena a quantidade em estoque
        self.estoque = estoque
    
    def exibir_informacoes(self):
        """
        Método que exibe as informações do produto.
        
        Mostra: nome, preço e quantidade em estoque.
        """
        # Cria e exibe a mensagem com as informações do produto
        info = f"Produto: {self.nome} | Preço: R$ {self.preco} | Estoque: {self.estoque} unidades"
        print(info)


class Venda:
    """
    Classe que representa uma Venda de produtos.
    
    Atributos:
        produto_vendido (Produto): Um objeto da classe Produto sendo vendido
        quantidade (int): A quantidade de unidades vendidas
    """
    
    def __init__(self, produto_vendido, quantidade):
        """
        Método construtor que inicializa uma nova venda.
        
        Args:
            produto_vendido (Produto): O objeto Produto sendo vendido
            quantidade (int): Quantidade de unidades vendidas
        """
        # Armazena o objeto Produto
        self.produto_vendido = produto_vendido
        
        # Armazena a quantidade de unidades vendidas
        self.quantidade = quantidade
    
    def finalizar_venda(self):
        """
        Método que finaliza a venda e calcula o total.
        
        Calcula o total multiplicando a quantidade pelo preço do produto
        e exibe uma mensagem com o resultado.
        """
        # Calcula o total: quantidade × preço do produto
        total = self.quantidade * self.produto_vendido.preco
        
        # Extrai o nome do produto do objeto armazenado
        nome_produto = self.produto_vendido.nome
        
        # Cria e exibe a mensagem de conclusão da venda
        mensagem = f"Venda de {nome_produto} finalizada. Total: R$ {total}"
        print(mensagem)


# ============================================================
# EXEMPLOS DE USO
# ============================================================

# Exemplo 1: Mouse Gamer
print("--- Exemplo 1 ---")
p1 = Produto("Mouse Gamer", 150.0, 10)
p1.exibir_informacoes()
venda1 = Venda(p1, 2)
venda1.finalizar_venda()

print()  # Linha em branco para melhor visualização

# Exemplo 2: Teclado Mecânico
print("--- Exemplo 2 ---")
p2 = Produto("Teclado Mecânico", 250.0, 5)
p2.exibir_informacoes()
venda2 = Venda(p2, 1)
venda2.finalizar_venda()

print()  # Linha em branco para melhor visualização

# Exemplo 3: Monitor
print("--- Exemplo 3 ---")
p3 = Produto("Monitor 24 polegadas", 800.0, 3)
p3.exibir_informacoes()
venda3 = Venda(p3, 2)
venda3.finalizar_venda()

# ============================================================
