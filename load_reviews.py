import duckdb

con = duckdb.connect("airbnb_analytics\\airbnb.duckdb")

con.execute("""
    CREATE OR REPLACE TABLE main.reviews AS
    SELECT * FROM read_csv(
        'airbnb_analytics\\seeds\\reviews.csv',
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
""")

count = con.execute("SELECT COUNT(*) FROM main.reviews").fetchone()[0]
print(f"✓ reviews chargé : {count} lignes")
con.close()