import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("sales_data.csv")

# Title
st.title("Sales & Revenue Analysis Dashboard")

# KPIs
total_revenue = df["Revenue"].sum()
total_sales = df["Quantity"].sum()
total_orders = len(df)
avg_revenue = df["Revenue"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_revenue:,}")
col2.metric("Total Sales", total_sales)
col3.metric("Orders", total_orders)
col4.metric("Average Revenue", f"₹{avg_revenue:,.0f}")

# Revenue Trend
st.subheader("Revenue Trend")

fig1 = px.line(
    df,
    x="Date",
    y="Revenue",
    markers=True,
    title="Revenue Over Time"
)

st.plotly_chart(fig1)

# Product Revenue
st.subheader("Top Products")

fig2 = px.bar(
    df,
    x="Product",
    y="Revenue",
    title="Revenue by Product"
)

st.plotly_chart(fig2)

# Region Revenue
st.subheader("Revenue by Region")

fig3 = px.pie(
    df,
    names="Region",
    values="Revenue",
    title="Region Revenue Distribution"
)

st.plotly_chart(fig3)

# Data Table
st.subheader("Sales Dataset")
st.dataframe(df)

# Insights
st.subheader("Business Insights")

st.write("""
1. Laptop generates the highest revenue.
2. North region contributes significant sales.
3. Revenue shows growth across the reporting period.
4. Product performance can be tracked through the dashboard.
""")