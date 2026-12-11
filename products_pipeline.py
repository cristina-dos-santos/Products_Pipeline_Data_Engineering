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
                receita_total REAL,
                margem_lucro REAL)''') #adicionar a coluna pedida

    for linha in leitor:
        if int(linha[1]) > 10:
            linha[3] = remover_ponto(linha[3])
            margem_lucro = round((linha[3] / float(linha[1])) - float(linha[2]),2) #perguntar sempre na equipa de negócio qual é a fórmula para calcular determinado valor ou kpi
            conexao.execute("INSERT INTO producao (produto, quantidade, preco_medio, receita_total, margem_lucro) VALUES (?, ?, ?, ?, ?)", (linha[0], linha[1], linha[2], linha[3], margem_lucro)) 

    conexao.commit() #gravar informacao
    print(conexao.execute("SELECT * FROM producao").fetchall())
    conexao.close() #fechar a conexao


print("Exercício concluído com sucesso!")