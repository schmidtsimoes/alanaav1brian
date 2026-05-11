# ============================================================
# PARTE 1: ABSTRAÇÃO - SISTEMA DE ALUGUEL DE BICICLETAS
# ============================================================
# 
# Este arquivo contém uma análise de quais atributos são
# essenciais e quais são irrelevantes para um sistema de
# aluguel de bicicletas.

# ============================================================
# ATRIBUTOS ESSENCIAIS (Importantes para o sistema funcionar)
# ============================================================

# 1. modelo_bicicleta
#    - Descrição: O tipo/modelo da bicicleta (ex: "Mountain Bike", "BMX")
#    - Por que é essencial: Ajuda a identificar o tipo de serviço oferecido
#    - Exemplo: "Mountain Bike Profissional"

# 2. codigo_bicicleta
#    - Descrição: Um identificador único para cada bicicleta
#    - Por que é essencial: Permite rastrear e diferenciar bicicletas
#    - Exemplo: "BIC-001", "BIC-002"

# 3. status_aluguel
#    - Descrição: O estado atual da bicicleta (Disponível, Alugada, Manutenção)
#    - Por que é essencial: Controla a disponibilidade para aluguéis
#    - Exemplo: "Disponível", "Alugada", "Manutenção"

# 4. valor_hora
#    - Descrição: O preço cobrado por hora de aluguel
#    - Por que é essencial: Necessário para calcular cobranças e receita
#    - Exemplo: 25.00 (R$ 25 por hora)

# ============================================================
# ATRIBUTOS IRRELEVANTES (Não importam para o sistema)
# ============================================================

# 1. cor_parede_loja
#    - Descrição: A cor da parede do local onde as bicicletas são armazenadas
#    - Por que é irrelevante: Não afeta nenhuma funcionalidade do sistema
#    - O sistema funcionaria igual quer a parede seja azul ou verde

# 2. signo_cliente
#    - Descrição: O signo do zodíaco da pessoa que aluga a bicicleta
#    - Por que é irrelevante: Não tem impacto no serviço de aluguel
#    - O sistema funcionaria igual para clientes de qualquer signo

# ============================================================
