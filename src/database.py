import sqlite3

def conectar_banco():

    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    return conexao, cursor

def criar_tabela_incidentes(conexao, cursor):
    sql_drop = "DROP TABLE IF EXISTS incidentes"  # ← Deleta se existir
    cursor.execute(sql_drop)

    sql_create = """
        CREATE TABLE incidentes (
        id_incidente TEXT PRIMARY KEY,
        data_abertura DATE,
        id_sistema INTEGER,
        id_status INTEGER,
        id_categoria INTEGER,
        id_severidade INTEGER,
        id_responsavel INTEGER,
        descricao TEXT,
        id_prioridade INTEGER,
        data_fechamento DATE,
        tempo_resolucao_dias INTEGER
        )
    """
    cursor.execute(sql_create)
    conexao.commit()

def criar_dimensao(conexao, cursor, nome_tabela, coluna_nome, coluna_id):

    sql_drop = f"DROP TABLE IF EXISTS {nome_tabela}"
    cursor.execute(sql_drop)

    sql_create = f"""
    CREATE TABLE {nome_tabela} (
    {coluna_id} INTEGER PRIMARY KEY,
    {coluna_nome} TEXT    
    )
    """
    cursor.execute(sql_create)
    conexao.commit()

def inserir_incidentes(conexao, cursor, transformados):

    for incidente in transformados:

        id_incidente = incidente["id_incidente"]
        data_abertura = incidente["data_abertura"]
        id_sistema = incidente["id_sistema"]
        id_status = incidente["id_status"]
        id_categoria = incidente["id_categoria"]
        id_severidade = incidente["id_severidade"]
        id_responsavel = incidente["id_responsavel"]
        descricao = incidente["descricao"]
        id_prioridade = incidente["id_prioridade"]
        data_fechamento = incidente["data_fechamento"]
        tempo_resolucao_dias = incidente["tempo_resolucao_dias"]

        data_fechamento_sql = "NULL" if data_fechamento is None else f"'{data_fechamento}'"
        descricao_sql = "NULL" if descricao is None else f"'{descricao}'"
        tempo_resolucao_dias_sql = "NULL" if tempo_resolucao_dias is None else tempo_resolucao_dias

        sql = f"""INSERT INTO incidentes (id_incidente, data_abertura, id_sistema, id_status, id_categoria, id_severidade, id_responsavel, descricao, id_prioridade, data_fechamento, tempo_resolucao_dias) 
        VALUES ('{id_incidente}', '{data_abertura}', {id_sistema}, {id_status}, {id_categoria}, {id_severidade}, {id_responsavel}, {descricao_sql}, {id_prioridade}, {data_fechamento_sql}, {tempo_resolucao_dias_sql})"""

        cursor.execute(sql)
    conexao.commit()

def inserir_dimensao(conexao, cursor, nome_tabela, coluna_nome, coluna_id, dados):

    for nome, id_item in dados.items():

        cursor.execute(f"INSERT INTO {nome_tabela} ({coluna_nome}, {coluna_id}) VALUES (?,?)", (nome, id_item))

    conexao.commit()