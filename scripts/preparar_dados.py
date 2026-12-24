# Importando a biblioteca pandas e a apelidando de pd

import pandas as pd

#Váriavel arquivo que vai guardar o caminho do arquivo
arquivo = "dados/brutos/2026-01-06-dados-abertos-precos-gasolina-etanol-semestral.csv"

#Aqui ele vai ler o arquivo csv que eu apontei e separar por ;, tipo de dado string e grava em uma variável tabela
tabela = pd.read_csv(arquivo, sep=";", dtype=str, encoding="utf-8-sig")

#tabela.shape mostra a quantidade de linhas e colunas, tabela.columns trás o nome de cada coluna, tabela["Produto"].value_counts(), dá uma select em produto e um count nas linhas e depois dá um GROUP BY em produto
print(tabela.shape)
print(tabela.columns)
print(tabela["Produto"].value_counts())