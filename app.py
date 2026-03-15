import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration

st.set_page_config(page_title="Superstore Sales Dashboard", layout="wide")

st.title("📊 Superstore Sales Analytics Dashboard")

# Load dataset

df = pd.read_csv("train.csv", encoding="latin1")

# Convert date columns

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)

# Feature engineering

df["Shipping Time"] = (df["Ship Date"] - df["Order Date"]).dt.days
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Order Weekday"] = df["Order Date"].dt.day_name()

# Sidebar filters

st.sidebar.header("🔎 Filter Data")

region = st.sidebar.multiselect(
"Select Region",
options=df["Region"].unique(),
default=df["Region"].unique()
)

category = st.sidebar.multiselect(
"Select Category",
options=df["Category"].unique(),
default=df["Category"].unique()
)

segment = st.sidebar.multiselect(
"Select Segment",
options=df["Segment"].unique(),
default=df["Segment"].unique()
)

df_selection = df.query(
"Region == @region & Category == @category & Segment == @segment"
)

# KPI Metrics

total_sales = round(df_selection["Sales"].sum(),2)
total_orders = df_selection["Order ID"].nunique()
unique_products = df_selection["Product Name"].nunique()
avg_shipping = round(df_selection["Shipping Time"].mean(),2)

st.subheader("📈 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales}")
col2.metric("Total Orders", total_orders)
col3.metric("Products Sold", unique_products)
col4.metric("Avg Shipping Time (days)", avg_shipping)

st.markdown("---")

# Sales by Category

st.subheader("Sales by Category")

sales_category = df_selection.groupby("Category")["Sales"].sum()

fig1, ax1 = plt.subplots()
sales_category.plot(kind="bar", ax=ax1)
ax1.set_ylabel("Sales")
st.pyplot(fig1)

# Sales by Region

st.subheader("Sales by Region")

sales_region = df_selection.groupby("Region")["Sales"].sum()

fig2, ax2 = plt.subplots()
sales_region.plot(kind="bar", ax=ax2)
ax2.set_ylabel("Sales")
st.pyplot(fig2)

# Sales by Segment

st.subheader("Sales by Customer Segment")

sales_segment = df_selection.groupby("Segment")["Sales"].sum()

fig3, ax3 = plt.subplots()
sales_segment.plot(kind="bar", ax=ax3)
st.pyplot(fig3)

# Top Products

st.subheader("Top 10 Products by Sales")

top_products = df_selection.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

fig4, ax4 = plt.subplots(figsize=(10,5))
top_products.plot(kind="barh", ax=ax4)
st.pyplot(fig4)

# Sales Trend

st.subheader("Sales Trend Over Time")

sales_trend = df_selection.groupby("Order Date")["Sales"].sum()

fig5, ax5 = plt.subplots(figsize=(10,5))
sales_trend.plot(ax=ax5)
ax5.set_ylabel("Sales")
st.pyplot(fig5)

# Shipping Time Analysis

st.subheader("Shipping Time by Ship Mode")

fig6, ax6 = plt.subplots()
sns.boxplot(data=df_selection, x="Ship Mode", y="Shipping Time")
st.pyplot(fig6)

st.markdown("---")

st.write("Dashboard created using Streamlit for sales data analysis.")
