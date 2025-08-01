import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Read the CSV file
df = pd.read_csv('product_details_Project.csv')

# Display initial missing values
print("Missing values before cleaning:\n", df.isna().sum())

# Drop rows where 'Product ID' is NaN
df.dropna(subset=['Product ID'], inplace=True)

# Clean and convert 'Stock Quantity'
df['Stock Quantity'] = (
    pd.to_numeric(df['Stock Quantity']
                  .astype(str)
                  .str.strip()
                  .replace('', np.nan),
                  errors='coerce')
)

# Clean and convert 'Price'
df['Price'] = (
    pd.to_numeric(df['Price']
                  .astype(str)
                  .str.strip()
                  .replace('', np.nan),
                  errors='coerce')
)

# Fill missing Location with 'Kolkata'
df['Location'] = df['Location'].fillna('Kolkata')

# Fill missing Price with the mean
df['Price'] = df['Price'].fillna(df['Price'].mean())

# Standardize Text Columns
for col in ['Location', 'Product Name', 'Category']:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.title()
    
# Convert Date of Purchase to datetime
df['DOP'] = pd.to_datetime(df['DOP'], format='%d-%m-%Y', errors='coerce')

# Drop completely useless columns if needed
df.drop(columns=[col for col in df.columns if 'Unnamed' in col], inplace=True)

# Final missing value check
print("\nMissing values after cleaning:\n", df.isna().sum())

# ********************* Save Cleaned CSV *********************
df.to_csv('cleaned_product_details.csv', index=False)

# ********************* Data Visualization *********************

# 1. Total Stock Quantity by Location
plt.figure(figsize=(10, 6))
sns.barplot(x='Location', y='Stock Quantity', data=df, estimator=sum, palette='Blues_d')
plt.title('Total Stock Quantity by Location')
plt.xlabel('Location')
plt.ylabel('Total Quantity')
plt.tight_layout()
plt.show()

# 2. Product Distribution by Category
plt.figure(figsize=(10, 6))
sns.countplot(x='Category', data=df, order=df['Category'].value_counts().index, palette='Set2')
plt.title('Product Distribution by Category')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Average Price by Category
plt.figure(figsize=(10, 6))
sns.barplot(x='Category', y='Price', data=df, estimator=np.mean, palette='coolwarm')
plt.title('Average Price by Category')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 4. Product Additions Over Time (by Month)
df['Month'] = df['DOP'].dt.to_period('M')
plt.figure(figsize=(12, 6))
sns.countplot(x='Month', data=df, order=sorted(df['Month'].dropna().unique()), palette='viridis')
plt.title('Product Additions Over Time (by Month)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. Stock Quantity of Top 5 Products
top_products = df.nlargest(8, 'Stock Quantity')
plt.figure(figsize=(10, 6))
sns.barplot(x='Product Name', y='Stock Quantity', data=top_products, palette='magma')
plt.title('Stock Quantity of Top 5 Products')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
