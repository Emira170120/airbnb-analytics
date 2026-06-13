{{ config(materialized='view', schema='silver') }}

SELECT
    id                                          AS host_id,
    name                                        AS host_name,
    is_superhost,
    created_at,
    updated_at
FROM {{ ref('bronze_hosts') }}
WHERE id IS NOT NULL