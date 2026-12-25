from pathlib import Path
import pandas as pd

entrada = Path("dados/brutos")
saida = Path("dados/tratados")
saida.mkdir(parents=True, exist_ok=True)

for arquivo in sorted(entrada.glob("*.csv")):
    tabela = pd.read_csv(arquivo, sep=";", dtype=str, encoding="utf-8-sig")
    goias = tabela[tabela["Estado - Sigla"] == "GO"]
    combustiveis = goias[goias["Produto"].isin(["ETANOL","GASOLINA"])]
    combustiveis.to_csv(saida / arquivo.name, sep=";", index=False)
    print(arquivo.name, combustiveis.shape)