{{ config(materialized='view', schema='bronze') }}

SELECT * FROM {{ ref('seed_full_moon_dates') }}