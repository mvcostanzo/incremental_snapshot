{{
  config(
    materialized = 'ephemeral',
    enabled = false
    )
}}
SELECT record_timestamp, city, value
FROM {{ source('population', 'city_population_append') }}
QUALIFY ROW_NUMBER() OVER (PARTITION BY city ORDER BY record_timestamp DESC) = 1