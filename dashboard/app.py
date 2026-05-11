import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data/Superstore.csv", encoding='latin1')

# Dashboard Title
st.title("Business Dashboard")

st.subheader("Dataset Preview")
st.dataframe(df.head())

# KPIs
st.subheader("Key Performance Indicators")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
average_order_value = df["Sales"].mean()
total_customers = df["Customer Name"].nunique()

st.metric("Total Sales", round(total_sales, 2))
st.metric("Total Profit", round(total_profit, 2))
st.metric("Average Order Value", round(average_order_value, 2))
st.metric("Total Customers", total_customers)

# Sales by Category
st.subheader("Sales by Category")

sales_by_category = df.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots()

sales_by_category.plot(kind='bar', ax=ax)

plt.xlabel("Category")
plt.ylabel("Sales")

st.pyplot(fig)

# Customer Segmentation
st.subheader("Customer Segmentation")

customer_sales = df.groupby("Customer Name")["Sales"].sum()

def segment_customer(sales):

    if sales > 10000:
        return "High Value"

    elif sales > 5000:
        return "Medium Value"

    else:
        return "Low Value"

customer_segments = customer_sales.apply(segment_customer)

segment_counts = customer_segments.value_counts()

fig2, ax2 = plt.subplots()

segment_counts.plot(kind='bar', ax=ax2)

plt.xlabel("Customer Type")
plt.ylabel("Number of Customers")

st.pyplot(fig2)