from generate_data import gerar_incidentes
from datetime import date, timedelta

tabela_sistemas = {
        "Portal de Vendas": 1,
        "API de pagamentos": 2,
        "Autenticação": 3,
        "Catálogo de Produtos": 4

}

tabela_categoria = {
    "Infraestrutura": 1, 
    "Banco de dados": 2,
    "Rede": 3,
    "Aplicação": 4
}

tabela_severidade = {
    "Baixa": 1,
    "Média": 2,
    "Alta": 3,
    "Crítica": 4
}

tabela_prioridade = {
    "Baixa": 1,
    "Média": 2,
    "Alta": 3
}

tabela_responsavel = {
    "Maria Silva": 1,
    "Carlos Macedo": 2,
    "Guilherme Silverio": 3,
    "Matheus Ferreira": 4,
    "Nathalia Moreira": 5,
    "Juliana Mendonça": 6
}

tabela_status = {
    "Em andamento": 1,
    "Aberto": 2,
    "Resolvido": 3,
    "Em espera": 4
    
}

def transformar_incidente(incidente):
    
    transformado = incidente.copy()

    # Criando o campos tempo_resolucao_dias
    if transformado["data_fechamento"] is None:
        transformado["tempo_resolucao_dias"] = None
    else:
        transformado["data_abertura"] = date.fromisoformat(incidente["data_abertura"])
        transformado["data_fechamento"] = date.fromisoformat(incidente["data_fechamento"])
        transformado["tempo_resolucao_dias"] = (transformado["data_fechamento"] - transformado["data_abertura"]).days

    # Mapeando id(s) dos campos
    transformado["id_sistema"] = tabela_sistemas[transformado["sistema"]] 
    transformado["id_categoria"] = tabela_categoria[transformado["categoria"]]
    transformado["id_severidade"] = tabela_severidade[transformado["severidade"]]
    transformado["id_prioridade"] = tabela_prioridade[transformado["prioridade"]]
    transformado["id_responsavel"] = tabela_responsavel[transformado["responsavel"]]
    transformado["id_status"] = tabela_status[transformado["status"]]
    
    return transformado

def transformar_incidentes(incidentes):
    # 1. Cria uma lista vazia pra guardar os transformados
    lista_transformada = []

    for incidente in incidentes:  
        lista_transformada.append(transformar_incidente(incidente))

    return lista_transformada

