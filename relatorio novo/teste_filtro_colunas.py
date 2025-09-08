import pandas as pd

# Criar um DataFrame de teste com várias colunas
df = pd.DataFrame({
    'data': ['2023-01-01', '2023-01-01', '2023-01-01', '2023-01-01'],
    'producao': [100, 200, 300, 400],
    'eficiencia': [0.8, 0.9, 0.7, 0.6],
    'tempo_producao': [2.5, 3.0, 4.0, 2.0],
    'item': ['Item A', 'Item B', 'Item C', 'Item D'],
    'descricao_item': ['Descrição A', 'Descrição B', 'Descrição C', 'Descrição D'],
    'CA01': [50, 0, 0, 0],
    'CA02': [0, 100, 0, 0],
    'CA03': [0, 0, 150, 0],
    'CA04': [0, 0, 0, 200],
    'Descrição Centro': ['Centro 1', 'Centro 2', 'Centro 3', 'Centro 4'],
    'lista_objetos': [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
})

# Função para classificar tipo de máquina
def classificar_tipo_maquina(maquina):
    if not isinstance(maquina, str):
        return "Ignorar"
    
    # Normaliza o código da máquina (remove espaços, converte para maiúsculo)
    maquina = maquina.strip().upper()
    
    if maquina.startswith("CA"):
        return "Planas"
    else:
        return "Outros"

# Lista estendida de colunas que não são máquinas (versão antiga)
colunas_padrao_antiga = [
    'data', 'producao', 'eficiencia', 'velocidade_id', 'hora_inicio', 'datetime_inicio', 
    'eh_dia_atual', 'primeira_data_hora', 'tipo_maquina', 'tempo_producao', 'maquina', 
    'ordem_servico', 'item', 'faca', 'parada', 'tempo_parada', 'turno', 'dia_produtivo', 
    'velocidade_real', 'velocidade_padrao', 'duracao_turno', 'id_velocidade', 
    'descricao_item', 'tempo_item_maquina'
]

# Lista estendida de colunas que não são máquinas (versão nova)
colunas_padrao_nova = [
    'data', 'producao', 'eficiencia', 'velocidade_id', 'hora_inicio', 'datetime_inicio', 
    'eh_dia_atual', 'primeira_data_hora', 'tipo_maquina', 'tempo_producao', 'maquina', 
    'ordem_servico', 'item', 'faca', 'parada', 'tempo_parada', 'turno', 'dia_produtivo', 
    'velocidade_real', 'velocidade_padrao', 'duracao_turno', 'id_velocidade', 
    'descricao_item', 'tempo_item_maquina', 'descricao_item', 'centro_trabalho', 'roteiro'
]

# Versão antiga: Não verifica se é lista ou texto longo
maquinas_candidatas_antiga = [col for col in df.columns 
              if col not in colunas_padrao_antiga 
              and not col.startswith('parada_')
              and not col.startswith('tipo_')
              and not col.startswith('maquinas_tipo_')]

# Versão nova: Adiciona verificações extras
# Adicionar outras colunas especiais conhecidas à lista de exclusão
for col in df.columns:
    try:
        if isinstance(df[col].iloc[0], (list, dict)) or pd.isna(df[col].iloc[0]):
            if col not in colunas_padrao_nova:
                colunas_padrao_nova.append(col)
        # Verificar se o conteúdo da coluna indica que não é uma máquina
        elif isinstance(df[col].iloc[0], str) and len(df[col].iloc[0]) > 20:
            # Coluna com texto longo provavelmente não é uma máquina
            if col not in colunas_padrao_nova:
                colunas_padrao_nova.append(col)
    except:
        pass

# Filtrar apenas máquinas reais (versão nova)
maquinas_candidatas_nova = [col for col in df.columns 
               if col not in colunas_padrao_nova 
               and not col.startswith('parada_')
               and not col.startswith('tipo_')
               and not col.startswith('maquinas_tipo_')
               and not col.startswith('Descrição')]

# Verificar se cada candidata é uma máquina válida (versão antiga)
maquinas_validas_antiga = []
for maquina in maquinas_candidatas_antiga:
    tipo = classificar_tipo_maquina(maquina)
    if tipo not in ['Ignorar', 'Desativada']:
        maquinas_validas_antiga.append(maquina)

# Verificar se cada candidata é uma máquina válida (versão nova)
maquinas_validas_nova = []
for maquina in maquinas_candidatas_nova:
    tipo = classificar_tipo_maquina(maquina)
    if tipo not in ['Ignorar', 'Desativada']:
        maquinas_validas_nova.append(maquina)

# Imprimir resultados
print("=== RESULTADOS DO TESTE DE FILTRO DE COLUNAS ===")
print(f"Todas as colunas: {list(df.columns)}")
print(f"\nMáquinas candidatas (versão antiga): {maquinas_candidatas_antiga}")
print(f"Máquinas válidas (versão antiga): {maquinas_validas_antiga}")
print(f"\nColunas adicionadas à lista de exclusão: {[col for col in colunas_padrao_nova if col not in colunas_padrao_antiga]}")
print(f"\nMáquinas candidatas (versão nova): {maquinas_candidatas_nova}")
print(f"Máquinas válidas (versão nova): {maquinas_validas_nova}")

# Calcular produção total apenas das máquinas válidas (versão antiga e nova)
# Versão antiga - filtrar antes de somar
maquinas_validas_antiga_num = [col for col in maquinas_validas_antiga 
                            if col in df.columns and pd.api.types.is_numeric_dtype(df[col])]
producao_total_antiga = sum(df[col].sum() for col in maquinas_validas_antiga_num)

# Versão nova
producao_total_nova = sum(df[col].sum() for col in maquinas_validas_nova)
print(f"\nProdução total (versão antiga): {producao_total_antiga}")
print(f"Produção total (versão nova): {producao_total_nova}")
