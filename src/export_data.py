import csv 
import os

def exportar_tabela(cursor, nome_tabela):

    os.makedirs("dados", exist_ok=True)
    cursor.execute(f"SELECT * FROM {nome_tabela}")
    linhas = cursor.fetchall()

    colunas = []
    for coluna in cursor.description:
        colunas.append(coluna[0])

    with open (f"dados/{nome_tabela}.csv", "w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(colunas)
        escritor.writerows(linhas)
