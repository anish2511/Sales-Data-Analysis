import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales.csv")

# Show first rows
print("First 5 rows:")
print(df.head())

# Basic info
print("\nData Info:")
df.info()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Clean data
df.dropna(inplace=True)

# Top products by sales
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False)

print("\nTop 5 Products:")
print(top_products.head())

# Bar chart
top_products.head().plot(kind='bar')
plt.title("Top 5 Products by Sales")
plt.show()

# Sales by region
df.groupby('Region')['Sales'].sum().plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales by Region")
plt.show()
df.groupby('Category')['Sales'].sum().plot(kind='bar')
plt.title("Sales by Category")
plt.show()
print("\nInsights:")
print("1. Copier is the highest selling product")
print("2. There is a significant gap between top and other products")
print("3. Sales are concentrated among few products")
