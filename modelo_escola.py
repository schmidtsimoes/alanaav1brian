# ============================================================
# PARTE 2: MODELO DE ESCOLA - CLASSE PROFESSOR
# ============================================================
# Este arquivo define a classe Professor com seus atributos
# e métodos para gerenciar professores e suas ações.

class Professor:
    """
    Classe que representa um Professor na escola.
    
    Atributos:
        nome (str): O nome completo do professor
        disciplina (str): A disciplina que o professor leciona
    """
    
    def __init__(self, nome, disciplina):
        """
        Método construtor que inicializa um novo professor.
        
        Args:
            nome (str): O nome do professor
            disciplina (str): A disciplina que ele leciona
        """
        # Armazena o nome do professor
        self.nome = nome
        
        # Armazena a disciplina que ele ensina
        self.disciplina = disciplina
    
    def lancar_nota(self):
        """
        Método que simula o professor lançando uma nota.
        
        Exibe uma mensagem confirmando a ação de lançamento de nota
        na disciplina específica do professor.
        """
        # Cria e exibe a mensagem com os dados do professor
        mensagem = f"O professor {self.nome} lançou uma nota na disciplina {self.disciplina}."
        print(mensagem)


# ============================================================
# EXEMPLO DE USO
# ============================================================

# Criar um objeto Professor com nome e disciplina
prof1 = Professor("Carlos", "Matemática")

# Chamar o método lancar_nota() para testar
prof1.lancar_nota()

# Outro exemplo
prof2 = Professor("Ana", "Português")
prof2.lancar_nota()

# ============================================================
