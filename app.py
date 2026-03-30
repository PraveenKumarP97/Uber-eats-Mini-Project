import streamlit as st

st.title("🍔 Food Delivery Analysis 🍟")

st.set_page_config(layout="wide")

st.subheader("🍽️ Uber Eats Analytics Platform")

st.markdown("### 📊 Explore Restaurant & Order Insights using SQL + Streamlit")

st.markdown("""*An interactive data analytics web application built using Streamlit and SQL to analyze Uber Eats restaurant and order datasets. 
                The platform enables filtering by city, cuisine, and order attributes, and provides visual dashboards for business insights. 
                It also features a Q&A module that allows users to query both restaurant and order data using SQL-backed responses.*""")
st.divider()

st.write("Overview 🔍")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Restaurants", "23158")

with col2:
    st.metric("Avg Rating", "3.82")

with col3:
    st.metric("Locations", "88")

st.divider()

# Navigation
st.subheader("🚀 Navigate")

st.page_link("pages/Dashboard.py", label="📊 Dashboard")
st.page_link("pages/Restaurant Q&A.py", label="🍽️ Restaurant Q&A")
st.page_link("pages/Orders Q&A.py", label="🧾 Orders Q&A")