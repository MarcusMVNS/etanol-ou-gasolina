select cnpj
from {{ ref('stg_precos_anp') }}
where length(cnpj) <> 14