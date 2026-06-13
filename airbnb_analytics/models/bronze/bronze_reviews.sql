{{ config(materialized='view', schema='bronze') }}

SELECT * FROM read_csv(
    '{{ env_var("DBT_PROJECT_DIR", "C:/Users/LENOVO/airbnb-analytics/airbnb_analytics") }}/seeds/reviews.csv',
    ignore_errors=true,
    strict_mode=false,
    columns={
        'listing_id': 'BIGINT',
        'date': 'VARCHAR',
        'reviewer_name': 'VARCHAR',
        'comments': 'VARCHAR',
        'sentiment': 'VARCHAR'
    }
)