#Lab do Curso de Fundamentos de Engenharia de Dados da DSA (Data Science Academy)

import csv
import sqlite3 as sqlite

def remover_ponto(valor):
    return int(valor.replace(".", ""))

#abrir o arquivo com os dados brutos
with open("producao_alimentos.csv", 'r') as file:
    #criar um leitor para ler o arquivo
    leitor = csv.reader(file)

    #pular a primeira linha, uma vez que contem os cabecalhos
    next(leitor)

    #criacao da BD
    conexao = sqlite.connect("lab_products_pipeline.db")

    #garante que a tabela esteja sempre actualizada e o que o ficheiro execute sem erros
    conexao.execute("DROP TABLE IF EXISTS producao")

    #criacao da tabela
    conexao.execute('''CREATE TABLE producao (
                produto TEXT,
                quantidade INTEGER,
                preco_medio REAL,
                receita_total REAL)''')

    for linha in leitor:
        if int(linha[1]) > 10:
            linha[3] = remover_ponto(linha[3])
            conexao.execute("INSERT INTO producao (produto, quantidade, preco_medio, receita_total) VALUES (?, ?, ?, ?)", linha)

    conexao.commit() #gravar informacao
    print(conexao.execute("SELECT * FROM producao").fetchall())
    conexao.close() #fechar a conexao


print("Terceira etapa concluída com sucesso!")