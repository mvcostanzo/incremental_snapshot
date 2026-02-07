{{
  config(
    materialized = 'ephemeral',
    )
}}

SELECT to_timestamp(observation_time) as observation_ts, station, temperature
FROM {{ source('weather', 'observations') }}
QUALIFY ROW_NUMBER() OVER (PARTITION BY station ORDER BY observation_time DESC) = 1