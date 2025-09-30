
import streamlit as st
import pandas as pd
import plotly.express as px

# Load Data
df = pd.read_csv("sales_data.csv")

st.set_page_config(page_title="Lulu Dubai Sales Dashboard", layout="wide")

st.title("📊 Lulu Dubai Sales Dashboard")
st.markdown("This dashboard shows sales data across Lulu's top 3 stores in Dubai with loyalty program segmentation.")

# Sidebar Filters
store_filter = st.sidebar.multiselect("Select Store(s)", options=df["Store"].unique(), default=df["Store"].unique())
loyalty_filter = st.sidebar.multiselect("Select Loyalty Program(s)", options=df["Loyalty_Program"].unique(), default=df["Loyalty_Program"].unique())

df_filtered = df[(df["Store"].isin(store_filter)) & (df["Loyalty_Program"].isin(loyalty_filter))]

# KPIs
total_sales = df_filtered["Sales"].sum()
avg_sales = df_filtered["Sales"].mean()
best_store = df_filtered.groupby("Store")["Sales"].sum().idxmax()

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"AED {total_sales:,.0f}")
col2.metric("Average Sales per Transaction", f"AED {avg_sales:,.2f}")
col3.metric("Best Performing Store", best_store)

# Charts
fig1 = px.bar(df_filtered, x="Store", y="Sales", color="Loyalty_Program", title="Sales by Store and Loyalty Program", barmode="group")
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.pie(df_filtered, names="Store", values="Sales", title="Sales Contribution by Store")
st.plotly_chart(fig2, use_container_width=True)

fig3 = px.line(df_filtered, x="Transaction_Date", y="Sales", color="Store", title="Sales Trend Over Time")
st.plotly_chart(fig3, use_container_width=True)
