{{ config(materialized='view', schema='silver') }}

SELECT
    id                                              AS listing_id,
    name                                            AS listing_name,
    room_type,
    CAST(REPLACE(price, '$', '') AS FLOAT)          AS price,
    host_id,
    minimum_nights,
    created_at,
    updated_at
FROM {{ ref('bronze_listings') }}
WHERE id IS NOT NULL