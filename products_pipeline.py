#Lab do Curso de Fundamentos de Engenharia de Dados da DSA (Data Science Academy)

import csv
import sqlite3 as sqlite

#criacao da BD
conexao = sqlite.connect("lab_products_pipeline.db")

conexao.execute('''CREATE TABLE producao (
                produto TEXT,
                quantidade INTEGER,
                preco_medio REAL,
                receita_total REAL
            )''')

conexao.commit() #gravar informacao
conexao.close() #fechar a conexao

#abrir o arquivo csv com os dados brutos
with open("producao_alimentos.csv", 'r') as file:
    #criar um leitor para ler o arquivo
    leitor = csv.reader(file)

    #pular a primeira linha, uma vez que contem os cabecalhos
    next(leitor)

    #conectar-se a BD
    conexao = sqlite.connect("lab_products_pipeline.db")

    for linha in leitor:
        conexao.execute("INSERT INTO producao (produto, quantidade, preco_medio, receita_total) VALUES (?, ?, ?, ?)", linha)

    conexao.commit() #gravar informacao
    conexao.close() #fechar a conexao

print("Primeira etapa concluída com sucesso!")