SELECT
    md5(concat_ws('|',  regexp_replace(cnpj_da_revenda, '[^0-9]', ''), TRIM(produto), data_da_coleta)) as preco_id,
    regexp_replace(cnpj_da_revenda, '[^0-9]', '') as cnpj,
    TRIM(revenda) as revenda,
    TRIM(bandeira) as bandeira,
    TRIM(municipio) as municipio,
    trim(estado_sigla) as uf,
    TRIM(produto) as produto,
    TO_DATE(data_da_coleta, 'dd/MM/yyyy') as data_coleta,
    CAST(REPLACE(valor_de_venda, ',','.') as decimal(10,2)) as preco_venda,
    arquivo_origem
FROM {{ source('bronze', 'raw_precos_anp') }}