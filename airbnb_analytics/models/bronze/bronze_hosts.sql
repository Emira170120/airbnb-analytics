{{ config(materialized='view', schema='bronze') }}

SELECT * FROM {{ ref('hosts') }}