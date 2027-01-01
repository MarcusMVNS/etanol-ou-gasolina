# Etanol ou gasolina: quando compensa em Goiás?

Análise de 50.806 preços coletados pela ANP em 522 postos de 17 municípios goianos, de janeiro de 2024 a novembro de 2026.

**Resposta curta:** o etanol compensou em 23 dos 35 meses analisados. Em 2024, compensou o ano inteiro. Em 2025 e 2026, principalmente no segundo semestre.

## Painel

![Visão geral: preços médios e relação por município](imagens/visao-geral.png)

![Quando o etanol compensou: relação mensal e linha de 70%](imagens/quando-compensa.png)

## Como saber se compensa

Um carro flex roda menos com um litro de etanol: em média, cerca de 70% do que roda com um litro de gasolina. Por isso, a análise divide um preço pelo outro:

```
relação = preço médio do etanol / preço médio da gasolina
```

- **Abaixo de 70%:** compensa etanol.
- **Acima de 70%:** compensa gasolina.

## Resultados

1. **O etanol compensou em 23 de 35 meses.** Foram todos os 12 meses de 2024, 4 de 2025 e 7 de 2026 (até novembro).
2. **Em 2025 e 2026, a vantagem se concentrou no segundo semestre.** Dos 11 meses favoráveis ao etanol nesses dois anos, 8 foram de julho em diante. Isso pode ter relação com a safra da cana, mas os dados não provam a causa.
3. **A relação mudou muito em 2026.** Foi de 77,5% em fevereiro, o pior mês para o etanol, a 61,6% em agosto, o melhor.
4. **Rio Verde e Itumbiara estão entre as três melhores cidades para o etanol**, tanto no período todo quanto só em 2026.

## Arquitetura

```mermaid
flowchart LR
    A[CSV da ANP] --> B[Python]
    B --> C
    subgraph DB[Databricks]
        C[(Bronze)] -->|dbt| D[(Silver)]
        D -->|dbt| E[(Gold)]
    end
    E --> F[Power BI]
```

Os dados ficam no Databricks da bronze à gold. O dbt não armazena nada: ele envia o SQL, e o Databricks executa e grava as tabelas. O Power BI lê a camada gold diretamente do Databricks.

| Etapa | Onde ficam os dados | Ferramenta | O que faz |
|---|---|---|---|
| Preparação | Computador local | Python (pandas) | Lê os 10 arquivos, filtra Goiás, etanol e gasolina comum, e padroniza os nomes das colunas |
| Bronze | Databricks | SQL | Guarda os dados como texto, com o arquivo de origem de cada linha |
| Silver | Databricks | dbt | Converte datas e preços, padroniza o CNPJ e cria a chave de cada preço |
| Gold | Databricks | dbt | Organiza os dados em esquema estrela |
| Painel | Power BI (importação) | DAX | Calcula as medidas e apresenta os resultados |

**Ferramentas de desenvolvimento**

| Ferramenta | Uso |
|---|---|
| VS Code | Escrita do script Python e uso do Git |
| dbt Studio | Desenvolvimento e execução dos modelos e testes no navegador |
| GitHub | Versionamento do código Python, dos modelos dbt e do painel |

### Modelo de dados

| Tabela | Uma linha representa |
|---|---|
| `fct_preco` | Um preço coletado por posto, produto e data |
| `dim_posto` | Um posto, identificado pelo CNPJ |
| `dim_data` | Um dia do calendário |

### Testes

O dbt executa 14 testes a cada `dbt build`: chaves únicas e preenchidas, produtos válidos, CNPJ com 14 dígitos e correspondência entre a fato e as dimensões.

## Problemas que resolvi

**O mesmo posto com dois CNPJs.** A ANP registra o CNPJ ora com pontuação (`00.043.554/0001-76`), ora só com números (`00043554000176`). Para o banco, eram postos diferentes, e por isso o teste de unicidade passava mesmo com a dimensão errada. O problema só apareceu na revisão dos registros da tabela. Padronizei o CNPJ na silver, para que todas as tabelas seguintes recebessem o dado correto, e criei um teste que exige 14 dígitos. A dimensão ficou com 522 postos.

**Postos contados pelo nome.** Matriz e filiais usam a mesma razão social: são 485 nomes para 522 CNPJs. Por isso, a contagem usa o CNPJ.

**Um mês favorável que não existia.** O calendário vai até dezembro de 2026, mas os dados terminam em novembro. No DAX, o mês sem dados era tratado como zero e contava como favorável ao etanol. Ajustei a medida para ignorar meses sem preço.

## Limitações

- **A pesquisa é uma amostra.** Ela não cobre todos os postos nem todos os municípios de Goiás.
- **A regra dos 70% é uma média.** O rendimento varia conforme o carro e a forma de dirigir.
- **A cobertura muda entre os períodos.** Jataí, por exemplo, não tem registros em 2026. Sua média não inclui o período menos favorável ao etanol, o que melhora sua posição na comparação entre cidades.
- **São menos de três anos completos.** É pouco para confirmar um padrão que se repita todo ano.
- **A `dim_posto` guarda só o cadastro mais recente.** Trocas de bandeira e de nome ao longo do tempo não ficam registradas.

## Como executar

**Pré-requisitos:** Python 3, uma conta no Databricks (a Free Edition é suficiente), dbt e Power BI Desktop.

1. Baixe os arquivos de combustíveis automotivos na [página da ANP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) e salve os CSVs em `dados/brutos`.
2. Na pasta principal do projeto, prepare os dados:
   ```
   pip install pandas
   python scripts/preparar_dados.py
   ```
3. Envie os arquivos de `dados/tratados` para um volume no Databricks e crie a tabela `workspace.bronze.raw_precos_anp`:
   ```sql
   CREATE OR REPLACE TABLE workspace.bronze.raw_precos_anp AS
   SELECT *,
          _metadata.file_name AS arquivo_origem,
          current_timestamp() AS carregado_em
   FROM read_files('/Volumes/workspace/bronze/anp',
     format => 'csv', sep => ';', header => true,
     inferColumnTypes => false);
   ```
4. Configure a conexão do dbt com o Databricks e construa os modelos:
   ```
   dbt build
   ```
5. Abra `powerbi/etanol_ou_gasolina.pbix` e atualize os dados.

## Estrutura do repositório

```
├── imagens/      prints do painel
├── metadados/    dicionário de dados da ANP
├── models/
│   ├── staging/  camada silver
│   └── marts/    camada gold
├── powerbi/      arquivo do painel
├── scripts/      preparação dos dados em Python
└── tests/        teste do CNPJ
```

Os CSVs não ficam nesta pasta porque são públicos e grandes. Use o link da ANP para baixá-los.

## Fonte

Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP), [Série Histórica de Preços de Combustíveis](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis).

## Autor

Marcus Vinícius Nunes Silva, estudante de Sistemas de Informação no IF Goiano, Campus Ceres.