{{ config(materialized='table', schema='gold') }}

SELECT
    r.review_date,
    r.sentiment,
    COUNT(*)                                        AS total_reviews,
    MAX(CASE WHEN f.full_moon_date IS NOT NULL 
             THEN 1 ELSE 0 END)                     AS is_full_moon
FROM {{ ref('silver_reviews') }} r
LEFT JOIN {{ ref('silver_full_moon_dates') }} f 
       ON r.review_date = f.full_moon_date
GROUP BY r.review_date, r.sentiment