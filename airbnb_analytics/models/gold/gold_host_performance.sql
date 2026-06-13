{{ config(materialized='table', schema='gold') }}

SELECT
    h.host_id,
    h.host_name,
    h.is_superhost,
    COUNT(DISTINCT l.listing_id)    AS total_listings,
    AVG(l.price)                    AS avg_price,
    SUM(r.total_reviews)            AS total_reviews
FROM {{ ref('silver_hosts') }} h
LEFT JOIN {{ ref('silver_listings') }} l ON h.host_id = l.host_id
LEFT JOIN {{ ref('gold_listings_summary') }} r ON l.listing_id = r.listing_id
GROUP BY ALL