from generate_data import gerar_incidentes
from validate_data import validar_dados_incidente
from transform_data import transformar_incidente, transformar_incidentes
from database import conectar_banco, criar_tabela, inserir_incidentes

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
    transformados, invalidos, totais = executar_pipeline(15)
    print(f'Total de incidentes: {len(totais)}')
    print(f'Total de incidentes Válidos: {len(transformados)}')
    print(f'Total de incidentes Iválidos: {len(invalidos)}')

    # Conectar ao banco
    conexao, cursor = conectar_banco()

    # Criar tabela
    criar_tabela(conexao, cursor)

    # Inserir dados
    inserir_incidentes(conexao, cursor, transformados)

    # Fechar
    conexao.close()

    print("✅ Dados salvos no banco!")

