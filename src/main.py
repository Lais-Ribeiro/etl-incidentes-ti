from generate_data import gerar_incidentes
from validate_data import validar_dados_incidente, validacoes
from transform_data import transformar_incidente, transformar_incidentes, tabela_sistemas, tabela_categoria, tabela_severidade, tabela_prioridade, tabela_responsavel, tabela_status
from database import conectar_banco, criar_tabela_incidentes, inserir_incidentes, inserir_dimensao, criar_dimensao
from export_data import exportar_tabela
import logging

def separar_validos_invalidos(incidentes):

    incidentes_validos = []
    incidentes_invalidos = []

    for incidente in incidentes:
        resultado = validar_dados_incidente(incidente)

        if resultado:
            incidentes_validos.append(incidente)
        else:
            incidentes_invalidos.append(incidente)
            for campo, funcao in validacoes.items():
                if not funcao(incidente):
                    logging.warning(f"{incidente['id_incidente']}: campo inválido: {campo}")

    return incidentes_validos, incidentes_invalidos

def executar_pipeline(quantidade):

    totais = gerar_incidentes(quantidade)
    validos, invalidos = separar_validos_invalidos(totais)
    transformados = transformar_incidentes(validos)

    return transformados, invalidos, totais

if __name__ == "__main__":

    logging.basicConfig(
    filename="pipeline.log",
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )
    
    transformados, invalidos, totais = executar_pipeline(1000)
    print(f'Total de incidentes: {len(totais)}')
    print(f'Total de incidentes Válidos: {len(transformados)}')
    print(f'Total de incidentes Iválidos: {len(invalidos)}')

    # Conectar ao banco
    conexao, cursor = conectar_banco()

    # Criar tabela incidentes
    criar_tabela_incidentes(conexao, cursor)
    # Inserir dados na tabela incidentes
    inserir_incidentes(conexao, cursor, transformados)

    # Criar tabela sistema
    criar_dimensao(conexao, cursor, "sistemas", "sistema", "id_sistema")
    # Inserir dados na tabela sistema 
    inserir_dimensao(conexao, cursor, "sistemas", "sistema", "id_sistema", tabela_sistemas)

    # Criar tabela categorias
    criar_dimensao(conexao, cursor, "categorias", "categoria", "id_categoria")
    # Inserir dados na tabela categorias 
    inserir_dimensao(conexao, cursor, "categorias", "categoria", "id_categoria", tabela_categoria)

    # Criar tabela severidades
    criar_dimensao(conexao, cursor, "severidades", "severidade", "id_severidade")
    # Inserir dados na tabela severidades 
    inserir_dimensao(conexao, cursor, "severidades", "severidade", "id_severidade", tabela_severidade)

    # Criar tabela prioridades
    criar_dimensao(conexao, cursor, "prioridades", "prioridade", "id_prioridade")
    # Inserir dados na tabela prioridades
    inserir_dimensao(conexao, cursor, "prioridades", "prioridade", "id_prioridade", tabela_prioridade)

    # Criar tabela responsaveis
    criar_dimensao(conexao, cursor, "responsaveis", "responsavel", "id_responsavel")
    # Inserir dados na tabela responsaveis
    inserir_dimensao(conexao, cursor, "responsaveis", "responsavel", "id_responsavel", tabela_responsavel)

    # Criar tabela status
    criar_dimensao(conexao, cursor, "status", "status", "id_status")
    # Inserir dados na tabela status
    inserir_dimensao(conexao, cursor, "status", "status", "id_status", tabela_status)

    tabelas = ["incidentes", "sistemas", "categorias", "severidades", "prioridades", "responsaveis", "status"]

    for tabela in tabelas:
        exportar_tabela(cursor, tabela)

    # Fechar
    conexao.close()

    print("✅ Dados salvos no banco!")

