{{ config(materialized='table', schema='gold') }}

SELECT
    l.listing_id,
    l.listing_name,
    l.room_type,
    l.price,
    l.minimum_nights,
    h.host_name,
    h.is_superhost,
    COUNT(r.listing_id)         AS total_reviews,
    AVG(CASE WHEN r.sentiment = 'positive' THEN 1.0
             WHEN r.sentiment = 'negative' THEN 0.0
             ELSE 0.5 END)      AS avg_sentiment_score
FROM {{ ref('silver_listings') }} l
LEFT JOIN {{ ref('silver_hosts') }} h ON l.host_id = h.host_id
LEFT JOIN {{ ref('silver_reviews') }} r ON l.listing_id = r.listing_id
GROUP BY ALL