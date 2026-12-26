from generate_data import gerar_incidentes
from validate_data import validar_dados_incidente
from transform_data import transformar_incidente, transformar_incidentes, tabela_sistemas, tabela_categoria
from database import conectar_banco, criar_tabela_incidentes, inserir_incidentes, inserir_dimensao, criar_dimensao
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
    
    transformados, invalidos, totais = executar_pipeline(15)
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

    # Fechar
    conexao.close()

    print("✅ Dados salvos no banco!")

