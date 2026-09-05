from generate_data import gerar_incidentes
from validate_data import validar_dados_incidente
from transform_data import transformar_incidente, transformar_incidentes

# Gera 10 incidentes
incidentes = gerar_incidentes(10)

# Separa válidos e inválidos
validos = [inc for inc in incidentes if validar_dados_incidente(inc)]
invalidos = [inc for inc in incidentes if not validar_dados_incidente(inc)]

# Transforma os válidos
transformados = transformar_incidentes(validos)

# Exibe resultados
print(f"Total gerado: {len(incidentes)}")
print(f"Total válido: {len(validos)}")
print(f"Total inválido: {len(invalidos)}")
print(f"Total transformado: {len(transformados)}\n")

print("===== INCIDENTES TRANSFORMADOS =====")
for inc in transformados:
    for chave, valor in inc.items():
        print(f"{chave}: {valor}")
    print("=========================================")