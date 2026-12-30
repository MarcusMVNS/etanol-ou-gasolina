SELECT
    preco_id,
    data_coleta,
    cnpj,
    produto,
    preco_venda
FROM {{ ref('stg_precos_anp') }}
