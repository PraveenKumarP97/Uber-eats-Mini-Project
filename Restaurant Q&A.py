import streamlit as st
import pandas as pd
from db import get_engine

st.set_page_config(layout="wide")
st.title("🍽️ Restaurant Performance Analysis")

engine = get_engine()

# -----------------------------
# QUESTIONS STRUCTURE (FIXED)
# -----------------------------
questions = {
    "Which Bangalore locations have the highest average restaurant ratings?": {
        "queries": [
            """
            select location as Location, count(*) as Total_Restaurants, avg(rate) as Average_Rating from uber_eats.db group by location order by avg(rate) desc
            """
        ],
        "comments": ["NOTE: The top DataFrame highlights locations with the best ratings and their corresponding restaurant counts."]
    },

    "Which locations are over-saturated with restaurants?": {
        "queries": [
            """
            select location as Location, avg(rate) as Average_Rating, count(*) as Total_Restaurants from uber_eats.db group by location having count(*)>100 order by count(*) desc
            """,

            """
            select location as Location, avg(rate) as Average_Rating, count(*) as Total_Restaurants from uber_eats.db group by location having count(*)>100 and avg(rate)<3.8 order by count(*) desc
            """
        ],
        "comments": [
            "INSIGHT: The top DataFrame displays Over-saturated areas with many restaurants, whereas the bottom DataFrame shows the average poor ratings (<3.8) in those areas, offering valuable business insights."
        ]
    },

    "Does online ordering improve restaurant ratings?": {
        "queries": [
            """
            select online_order as Online_Order, avg(rate) as Average_Rating from uber_eats.db group by online_order order by avg(rate) desc
            """,
            """
            select online_order as Online_Order, avg(`approx_cost(for two people)`) as Two_Person_Spend, avg(votes) as Votes, avg(rate) as Average_Rating from uber_eats.db group by online_order order by avg(rate) desc
            """
        ],
        "comments": ["INSIGHT: The ratings remain nearly the same for both online and non-online restaurants. However, non-online restaurants tend to have higher Cost for Two and receive more Votes, suggesting better perceived value or popularity."]
    },

    "Does table booking correlate with higher customer ratings?": {
        "queries": [
            "select book_table as Table_Reservation, avg(`approx_cost(for two people)`) as Two_Person_Spend, avg(votes) as Votes, avg(rate) as Average_Rating from uber_eats.db group by book_table order by avg(rate) desc"
           ],
        "comments": ["NOTE: The DataFrame shows that restaurants with table booking tend to receive higher ratings, along with higher spending and more votes. So, the Table Reservation is correlated with Higher ratings."]
    },

    "What price range delivers the best customer satisfaction?": {
        "queries": [
            """select avg(`approx_cost(for two people)`) as Two_Person_Spend, count(*) as Total_Restaurants, avg(rate) as Average_Rating, 
                 case 
                    when avg(`approx_cost(for two people)`)>=2000 then 'Expensive' 
                    when avg(`approx_cost(for two people)`)>=800 then 'Moderate' 
                    else 'Affordable' 
                    END AS Budget_Category from uber_eats.db
                    group by `approx_cost(for two people)` having count(*)>100  order by avg(rate) desc""",
                    """Select Budget_Category, Avg(cost) as Two_Person_Spend, count(*) as Total_Restaurants, avg(rate) as Average_Rating from (Select `approx_cost(for two people)` as Cost, rate,
        CASE 
            WHEN `approx_cost(for two people)` >= 2000 THEN 'Expensive'
            WHEN `approx_cost(for two people)` >= 800 THEN 'Moderate'
            ELSE 'Affordable'
        END AS Budget_Category
    from db
) as SUB group by Budget_Category having count(*) > 100 order by Average_Rating DESC"""
        ],
        "comments": ["INSIGHT: While the Top DataFrame focuses on expenditure and ratings, the below one classifies budgets as Categories to better understand rating trends."]
    },

    "What is the relationship between restaurant cost and rating?": {
        "queries": [
            """select avg(`approx_cost(for two people)`) as Two_Person_Spend, count(*) as Total_Restaurants, avg(rate) as Average_Rating from uber_eats.db 
                    group by `approx_cost(for two people)` order by `approx_cost(for two people)`"""
        ],
        "comments": ["NOTE: The data shows that restaurant ratings do not have a strong linear relationship with cost. Mid-range restaurants (₹200–₹800) maintain fairly stable ratings, while higher-priced restaurants show only slightly better and inconsistent ratings. Overall, customer satisfaction depends more on service and experience quality than on price alone."]
    },

    "Which locations are ideal for premium restaurant onboarding?": {
        "queries": [
            """select location as Location, avg(`approx_cost(for two people)`) as Two_Person_Spend, count(*) as Total_Restaurants, sum(votes) as Votes, avg(rate) as Average_Rating from uber_eats.db 
                group by location having avg(rate)>3.8 and avg(`approx_cost(for two people)`)>=1000 order by Average_Rating DESC, Two_Person_Spend DESC"""
        ],
        "comments": ["NOTES: The DataFrame merges cost, rating, and location factors to provide insights for premium business expansion strategies."]
    },

    "Which locations show high demand but lower average ratings?": {
        "queries": [
            """select location as Location, count(*) as Total_Restaurants, sum(votes) as Votes, sum(votes)/count(*) as Votes_per_Restaurant, avg(rate) as Average_Rating from uber_eats.db 
                    group by location having sum(votes)>10000 and avg(rate)<3.8 order by sum(votes)/count(*) desc, avg(rate) asc"""
        ],
        "comments": ["NOTES: The DataFrame pinpoints high-demand locations with low ratings, indicating areas where quality improvement initiatives can be implemented."]
    },

    "Which cuisines are most common in Bangalore?": {
        "queries": [            
        "SELECT CASE WHEN cuisines LIKE '%%North Indian%%' THEN 'North Indian' "
        "WHEN cuisines LIKE '%%Chinese%%' THEN 'Chinese' "
        "WHEN cuisines LIKE '%%South Indian%%' THEN 'South Indian' "
        "WHEN cuisines LIKE '%%Italian%%' THEN 'Italian' "
        "WHEN cuisines LIKE '%%Cafe%%' THEN 'Cafe' "
        "WHEN cuisines LIKE '%%Biryani%%' THEN 'Biryani' "
        "WHEN cuisines LIKE '%%Fast Food%%' THEN 'Fast Food' "
        "WHEN cuisines LIKE '%%Continental%%' THEN 'Continental' "
        "WHEN cuisines LIKE '%%Mughlai%%' THEN 'Mughlai' "
        "WHEN cuisines LIKE '%%Desserts%%' THEN 'Desserts' "
        "ELSE 'Other' END AS cuisine_type, "
        "COUNT(*) AS Total_Restaurants "
        "FROM uber_eats.db "
        "GROUP BY cuisine_type "
        "ORDER BY Total_Restaurants DESC"
        ],
        "comments": ["NOTE: The DataFrame identifies the most common cuisines in Bangalore based on the Uber Eats dataset."]
    },

    "Which cuisines receive the highest average ratings?": {
        "queries": [            
        "SELECT CASE WHEN cuisines LIKE '%%North Indian%%' THEN 'North Indian' "
        "WHEN cuisines LIKE '%%Chinese%%' THEN 'Chinese' "
        "WHEN cuisines LIKE '%%South Indian%%' THEN 'South Indian' "
        "WHEN cuisines LIKE '%%Italian%%' THEN 'Italian' "
        "WHEN cuisines LIKE '%%Cafe%%' THEN 'Cafe' "
        "WHEN cuisines LIKE '%%Biryani%%' THEN 'Biryani' "
        "WHEN cuisines LIKE '%%Fast Food%%' THEN 'Fast Food' "
        "WHEN cuisines LIKE '%%Continental%%' THEN 'Continental' "
        "WHEN cuisines LIKE '%%Mughlai%%' THEN 'Mughlai' "
        "WHEN cuisines LIKE '%%Desserts%%' THEN 'Desserts' "
        "ELSE 'Other' END AS cuisine_type, "
        "COUNT(*) AS Total_Restaurants, "
        "avg(rate) as Average_Ratings from uber_eats.db "
        "group by cuisine_type order by Average_Ratings desc"
        ],
        "comments": ["NOTE: The Dataframe identifies the highest average rated cuisines in Bangalore based on the Uber Eats dataset."]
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