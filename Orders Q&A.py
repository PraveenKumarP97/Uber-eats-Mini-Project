import streamlit as st
import pandas as pd
from db import get_engine

st.set_page_config(layout="wide")
st.title("🛵 Data-Driven Order Analysis")

engine = get_engine()

# -----------------------------
# QUESTIONS STRUCTURE (FIXED)
# -----------------------------
questions = {
    "Which payment_method is most popular for high-value orders?": {
        "queries": [
            """
        select payment_method as Payment, count(*) as No_of_payment, sum(order_value) as Total_payment from uber_eats.Orders group by payment_method order by count(*) desc            """
        ],
        "comments": ["NOTE: The DataFrame highlights locations with the best ratings and their corresponding restaurant counts along with the Total Payment made by each method."]
    },

    "Top Revenue Generators: Which 3 restaurants have the highest total sum of order_value?": {
        "queries": [
            """
            select restaurant_name as Name, sum(order_value) as Total_Revenue from uber_eats.Orders group by restaurant_name order by sum(order_value) desc LIMIT 3
            """
        ],
        "comments": ["NOTE: The Dataframe highlights the three restaurants with the highest total revenue from orders."]
    },

    "Which month in 2025 had the highest number of orders?": {
        "queries": [
            """
            select monthname(order_date), count(order_value) from uber_eats.Orders where year(order_date)=2025 group by monthname(order_date) order by count(order_value) desc
            """
        ],
        "comments": ["NOTE: The Dataframe displays the distribution of orders on a month-by-month basis."]
    },

    "For every restaurant, calculate what percentage of the total platform revenue they are responsible for": {
        "queries": [
            """
            select restaurant_name as Name, round((sum(order_value)/(select sum(order_value) from uber_eats.Orders))*100,3) as Revenue_Percentage from uber_eats.Orders 
                    group by restaurant_name order by Revenue_Percentage desc
            """
        ],
        "comments": ["NOTE: The DataFrame highlights each restaurant’s share of total orders as a percentage."]

},

    "For each payment_method, find the Top 2 restaurants with the highest total order_value": {
        "queries": [
            """
            select * from (select payment_method as Payment, restaurant_name as Name, sum(order_value) as Total_revenue, dense_rank() over(partition by payment_method order by sum(order_value) desc) as Rank from uber_eats.Orders 
                    group by restaurant_name, payment_method) as Sub where rank<=2 order by Payment, Rank
            """
        ],
        "comments": ["NOTE: It presents the leading 2 restaurants in terms of total order earnings.."]
}
}
# -----------------------------
# UI
# -----------------------------
selected_q = st.selectbox("Choose a Question", list(questions.keys()))

# -----------------------------
# RUN BUTTON
# -----------------------------
if st.button("Run Query"):
    try:
        selected_data = questions[selected_q]

        if not isinstance(selected_data, dict):
            st.error("Invalid question format")
            st.stop()

        queries = selected_data["queries"]
        comments = selected_data.get("comments", [])

        for i, query in enumerate(queries):
            df = pd.read_sql(query, engine)

            st.subheader(f"DataFrame     {i+1}")
            st.dataframe(df, hide_index=True, use_container_width=False)

            # 👉 show comment AFTER each dataframe (if exists)
            if i < len(comments):
                st.info(comments[i])

            # 👉 add separator except last
            if i < len(queries) - 1:
                st.markdown("---")

    except Exception as e:
        st.error(e)