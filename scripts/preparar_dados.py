from pathlib import Path
import pandas as pd

entrada = Path("dados/brutos")
saida = Path("dados/tratados")
saida.mkdir(parents=True, exist_ok=True)

for arquivo in sorted(entrada.glob("*.csv")):
    tabela = pd.read_csv(arquivo, sep=";", dtype=str, encoding="utf-8-sig")
    tabela.columns = (
    tabela.columns.str.lower()
    .str.replace(" - ","_")
    .str.replace(" ","_")
    )
    goias = tabela[tabela["estado_sigla"] == "GO"]
    combustiveis = goias[goias["produto"].isin(["ETANOL","GASOLINA"])]
    combustiveis.to_csv(saida / arquivo.name, sep=";", index=False)

    print(arquivo.name, combustiveis.shape)
