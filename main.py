import pandas as pd                  # Importa o Pandas para ler e manipular tabelas (DataFrames)
import math                          # Importa a biblioteca matemática para cálculos combinatórios
from itertools import combinations   # Importa a função para gerar combinações sem repetição

# ==========================================
# 1. LEITURA E LIMPEZA DOS DADOS
# ==========================================

# Lê o arquivo CSV e carrega os dados em uma tabela (DataFrame)
df = pd.read_csv('produtos.csv')

# Filtra apenas as linhas onde o estoque é maior que zero e cria uma cópia segura
df_disponiveis = df[df['estoque'] > 0].copy()

# ==========================================
# 2. CÁLCULO COMBINATÓRIO
# ==========================================

n = len(df_disponiveis)              # Conta quantos produtos sobraram disponíveis (n = 6)
k = 3                                # Define que cada kit terá exatamente 3 produtos
total_combinacoes = math.comb(n, k)  # Calcula o total de combinações possíveis: C(6, 3) = 20

# Exibe no terminal a quantidade de itens disponíveis e o total de combinações
print(f"Produtos disponíveis em estoque: {n}")
print(f"Total de combinações possíveis (C_{n},{k}): {total_combinacoes}\n")

# ==========================================
# 3. GERAÇÃO DOS KITS E 4. REGRA DE NEGÓCIO
# ==========================================

kits_validos = []  # Lista vazia para guardar apenas os kits aprovados na regra de preço

# Transforma cada linha da tabela em um objeto e gera todos os trios (combos) possíveis
for combo in combinations(df_disponiveis.itertuples(index=False), k):
    
    # Soma o preço dos 3 produtos que formam o kit atual
    preco_total = sum(item.preco for item in combo)
    
    # Verifica se o valor total do kit está entre R$ 250,00 e R$ 400,00 (inclusive)
    if 250.00 <= preco_total <= 400.00:
        
        # Junta os nomes dos 3 produtos separados por " + "
        nome_kit = " + ".join(item.produto for item in combo)
        
        # Aplica 10% de desconto (multiplica por 0.90) e arredonda para 2 casas decimais
        preco_com_desconto = round(preco_total * 0.90, 2)
        
        # Adiciona o kit aprovado na lista como um dicionário (que virará uma linha da tabela)
        kits_validos.append({
            'kit': nome_kit,
            'preco_total': preco_total,
            'preco_com_desconto': preco_com_desconto
        })

# ==========================================
# 5. EXPORTAÇÃO DO RESULTADO
# ==========================================

# Converte a lista de kits aprovados em uma nova tabela (DataFrame)
df_kits = pd.DataFrame(kits_validos)

# Ordena os kits do maior preço total para o menor (ordem decrescente)
df_kits = df_kits.sort_values(by='preco_total', ascending=False)

# Salva a tabela final no arquivo 'kits_sugeridos.csv' sem incluir a coluna de índice (0, 1, 2...)
df_kits.to_csv('kits_sugeridos.csv', index=False)

# Exibe a confirmação e mostra a tabela final formatada no terminal
print("Arquivo 'kits_sugeridos.csv' gerado com sucesso!")
print(df_kits.to_string(index=False))
