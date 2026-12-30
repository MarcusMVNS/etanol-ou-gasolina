WITH dias AS (
    SELECT explode(sequence(
        date '2024-01-01', date '2026-12-31', interval 1 day
    )) as data
) 

SELECT
    data,
    year(data) as ano,
    month(data) as mes,
    date_format(data,'yyyy-MM') as ano_mes
from dias