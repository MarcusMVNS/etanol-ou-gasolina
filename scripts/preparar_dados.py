# Importando a biblioteca pandas e a apelidando de pd

import pandas as pd

#Váriavel arquivo que vai guardar o caminho do arquivo
arquivo = "dados/brutos/2026-01-06-dados-abertos-precos-gasolina-etanol-semestral.csv"

#Aqui ele vai ler o arquivo csv que eu apontei e separar por ;, tipo de dado string e grava em uma variável tabela
tabela = pd.read_csv(arquivo, sep=";", dtype=str, encoding="utf-8-sig")

goias = tabela[tabela["Estado - Sigla"] == "GO"]
print("Goiás:", goias.shape)

combustiveis = goias[goias["Produto"].isin(["ETANOL", "GASOLINA"])]
print("Etanol e gasolina:", combustiveis.shape)
print(combustiveis["Produto"].value_counts())
print("Cidades:", combustiveis["Municipio"].nunique())
