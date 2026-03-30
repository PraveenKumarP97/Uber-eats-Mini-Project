import streamlit as st
import pandas as pd
from sqlalchemy import text
from db import get_engine

st.set_page_config(page_title="Dashboard", layout="wide")

st.title("📊 Uber Eats Restaurant Dashboard")

engine = get_engine()

st.sidebar.header("🔍 Filter Options")

# ---------------- CITY ----------------
with engine.connect() as conn:
    cities = conn.execute(text("SELECT DISTINCT location FROM db")).fetchall()

city_list = ["All"] + [c[0] for c in cities]
city = st.sidebar.selectbox("Location", city_list)

# ---------------- REST TYPE ----------------
with engine.connect() as conn:
    rest_types = conn.execute(text("SELECT DISTINCT rest_type FROM db")).fetchall()

rest_type_list = ["All"] + [r[0] for r in rest_types]
rest_type = st.sidebar.selectbox("Restaurant Type", rest_type_list)

# ---------------- CUISINES (NEW FILTER) ----------------
with engine.connect() as conn:
    cuisines = conn.execute(text("SELECT DISTINCT cuisines FROM db")).fetchall()

cuisine_list = ["All"] + [c[0] for c in cuisines]
cuisine = st.sidebar.selectbox("Cuisine", cuisine_list)

# ---------------- OTHER FILTERS ----------------
online_order = st.sidebar.selectbox("Online Order", ["All", "Yes", "No"])
book_table = st.sidebar.selectbox("Book Table", ["All", "Yes", "No"])

rating = st.sidebar.slider("Minimum Rating", 0.0, 5.0, 3.0)
votes = st.sidebar.slider("Minimum Votes", 0, 1000, 0)
cost = st.sidebar.slider("Max Cost (for two people)", 0, 2000, 1000)

# ---------------- BUTTON ----------------
run = st.sidebar.button("🚀 Show Results")

# ---------------- QUERY ----------------
if run:

    query = """
    SELECT * FROM db WHERE 1=1
    """

    if city != "All":
        query += f" AND location = '{city}'"

    if rest_type != "All":
        query += f" AND rest_type = '{rest_type}'"

    if cuisine != "All":
        query += f" AND cuisines LIKE '%{cuisine}%'"

    if online_order != "All":
        query += f" AND online_order = '{online_order}'"

    if book_table != "All":
        query += f" AND book_table = '{book_table}'"

    query += f" AND rate >= {rating}"
    query += f" AND votes >= {votes}"
    query += f" AND `approx_cost(for two people)` <= {cost}"

    query = text(query)

    with engine.connect() as conn:
        result = conn.execute(query)
        rows = result.fetchall()

        if result.returns_rows:
            df = pd.DataFrame(rows, columns=result.keys())

            st.subheader("🍽️ Filtered Restaurant Data")
            st.dataframe(df, use_container_width=True)
        else:
            st.warning("⚠️ No data found")