WITH postos as (
    SELECT
        cnpj, revenda, bandeira, municipio, uf, row_number() over(
            partition by cnpj
            order by data_coleta desc, preco_id
        ) as ordem
    FROM {{ ref('stg_precos_anp') }}

)

SELECT cnpj, revenda, bandeira, municipio, uf
FROM postos
WHERE ordem = 1

