"""CSC350 Lab 4: Pandas hands-on
Name:
Roll number:

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")
# 1a. Read sales.csv into a DataFrame called df. Print the first 5 rows.
import pandas as pd
df = pd.read_csv("sales.csv")
print (df.head(5))
# 1b. Print the shape and the list of column names.
print(df.shape)
print(df.columns.tolist())
# 1c. Print describe(), rounded to 1 decimal.
print(df.describe().round(1))
# 1d. Print how many DIFFERENT products there are. Hint: .nunique(
df.columns=df.columns.str.strip()
print(df.columns.tolist())


# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
df.columns = df.columns.str.strip().str.lower()
print("\n=== Task 2 ===")
# 2a
print(df[['product', 'qty']].head(3))
# 2b
print(df.loc[3, 'city'])
# 2c
print(df[df['city'] == 'Lahore'])
# 2d
print(df[(df['category'] == 'Electronics') & (df['price'] > 1000)][['product', 'city', 'price']])
# 2e
print(df.nlargest(3, 'qty')[['product', 'qty']])



# =====================================================================
# Task 3: Analyse (3 marks)
# =====================================================================
print("\n=== Task 3 ===")
# 3a. Add a column "revenue" = qty * price. Print the total revenue.
# 3b. Print total revenue for each category.
# 3c. Print total revenue for each city, largest first.
# 3d. Print the top 3 products by total qty sold.
# 3e. Print the order_id, product and revenue of the biggest order.
#     Hint: idxmax() gives the row label; use it with loc.
# 3f. Add a column "size": "Big" if revenue is 3000 or more, else "Small".
#     Print how many Big and Small orders there are.
print("\n=== Task 3 ===")
# 3a
df['revenue'] = df['qty'] * df['price']
print(df['revenue'].sum())
# 3b
print(df.groupby('category')['revenue'].sum())
# 3c
print(df.groupby('city')['revenue'].sum().sort_values(ascending=False))
# 3d
print(df.groupby('product')['qty'].sum().nlargest(3))
# 3e
print(df.loc[df['revenue'].idxmax(), ['order_id', 'product', 'revenue']])
# 3f
df['size'] = ['Big' if x >= 3000 else 'Small' for x in df['revenue']]
print(df['size'].value_counts())


# =====================================================================
# Task 4: Clean messy data (2.5 marks)
# =====================================================================
print("\n=== Task 4 ===")
# 4a. Read sales_messy.csv into m. Print how many values are missing
#     in each column.
# 4b. Remove duplicate rows.
# 4c. Fix the city names: remove extra spaces and use Title Case.
#     Hint: .str.strip().str.title()
# 4d. Convert qty to numbers; anything that is not a number becomes NaN.
# 4e. Fill missing prices with the MEDIAN price.
# 4f. Drop rows that still have missing values. Print m and its shape.
# 4g. Save the result as sales_clean.csv without the index.
print("\n=== Task 4 ===")
# 4a
m = pd.read_csv('sales_messy.csv')
m.columns = m.columns.str.strip().str.lower()
print(m.isna().sum())

# 4b
m = m.drop_duplicates()

# 4c
m['city'] = m['city'].astype(str).str.strip().str.title()

# 4d
m['qty'] = pd.to_numeric(m['qty'], errors='coerce')

# 4e
m['price'] = m['price'].fillna(m['price'].median())

# 4f
m = m.dropna()
print(m)
print(m.shape)

# 4g
m.to_csv('sales_clean.csv', index=False)
