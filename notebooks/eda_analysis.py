import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/Superstore.csv", encoding='latin1')
print(df.head())

print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())

df = df.dropna()
df = df.drop_duplicates()

total_sales = df["Sales"].sum()

print("Total Sales:", total_sales)

total_profit = df["Profit"].sum()

print("Total Profit:", total_profit)

average_order_value = df["Sales"].mean()

print("Average Order Value:", average_order_value)

total_customers = df["Customer Name"].nunique()

print("Total Customers:", total_customers)

top_category = df.groupby("Category")["Sales"].sum().idxmax()

print("Top Selling Category:", top_category)

customer_sales = df.groupby("Customer Name")["Sales"].sum()

print(customer_sales.head())

def segment_customer(sales):

    if sales > 10000:
        return "High Value"

    elif sales > 5000:
        return "Medium Value"

    else:
        return "Low Value"
    
customer_segments = customer_sales.apply(segment_customer)

print(customer_segments.head())

segment_counts = customer_segments.value_counts()

print(segment_counts)

import matplotlib.pyplot as plt

segment_counts.plot(kind='bar')

plt.title("Customer Segmentation")
plt.xlabel("Customer Type")
plt.ylabel("Number of Customers")

plt.show()