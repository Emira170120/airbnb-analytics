import streamlit as st
import duckdb

con = duckdb.connect("airbnb_analytics/airbnb.duckdb")

st.title("Airbnb Analytics Dashboard")

st.header("Indicateurs cles")
col1, col2, col3 = st.columns(3)
total_listings = con.execute("SELECT COUNT(*) FROM main_gold.gold_listings_summary").fetchone()[0]
total_reviews = con.execute("SELECT SUM(total_reviews) FROM main_gold.gold_listings_summary").fetchone()[0]
avg_price = con.execute("SELECT ROUND(AVG(price),2) FROM main_gold.gold_listings_summary").fetchone()[0]
col1.metric("Logements", f"{total_listings:,}")
col2.metric("Avis clients", f"{int(total_reviews):,}")
col3.metric("Prix moyen/nuit", f"${avg_price}")

st.header("Logements par type de chambre")
df_rooms = con.execute("SELECT room_type, COUNT(*) AS total FROM main_gold.gold_listings_summary GROUP BY room_type ORDER BY total DESC").df()
st.bar_chart(df_rooms.set_index("room_type"))

st.header("Top 10 hotes par nombre de logements")
df_hosts = con.execute("SELECT host_name, total_listings, avg_price, is_superhost FROM main_gold.gold_host_performance ORDER BY total_listings DESC LIMIT 10").df()
st.dataframe(df_hosts, use_container_width=True)

st.header("Impact des nuits de pleine lune sur les avis")
df_moon = con.execute("SELECT is_full_moon, sentiment, SUM(total_reviews) AS total FROM main_gold.gold_full_moon_impact GROUP BY is_full_moon, sentiment ORDER BY is_full_moon, sentiment").df()
df_moon["is_full_moon"] = df_moon["is_full_moon"].map({1: "Pleine lune", 0: "Nuit normale"})
st.bar_chart(df_moon.pivot(index="sentiment", columns="is_full_moon", values="total"))

st.header("Explorer les logements")
room_types = con.execute("SELECT DISTINCT room_type FROM main_gold.gold_listings_summary").df()["room_type"].tolist()
selected = st.selectbox("Type de chambre", ["Tous"] + room_types)
query = "SELECT listing_name, room_type, price, host_name, total_reviews FROM main_gold.gold_listings_summary"
if selected != "Tous":
    query += f" WHERE room_type = '{selected}'"
query += " ORDER BY total_reviews DESC LIMIT 50"
st.dataframe(con.execute(query).df(), use_container_width=True)

con.close()