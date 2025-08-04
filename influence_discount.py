import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("data/US_Regional_Sales_Data.csv")  # Update path if needed

# Clean numeric columns (remove commas, convert to float)
df['Unit Cost'] = df['Unit Cost'].replace(',', '', regex=True)
df['Unit Price'] = df['Unit Price'].replace(',', '', regex=True)

# Convert to numeric safely
df['Unit Cost'] = pd.to_numeric(df['Unit Cost'], errors='coerce')
df['Unit Price'] = pd.to_numeric(df['Unit Price'], errors='coerce')
df['Discount Applied'] = pd.to_numeric(df['Discount Applied'], errors='coerce')
df['Order Quantity'] = pd.to_numeric(df['Order Quantity'], errors='coerce')

# Drop rows with missing values in required columns
df = df.dropna(subset=['Unit Cost', 'Unit Price', 'Discount Applied', 'Order Quantity'])

# Final conversion
df['Order Quantity'] = df['Order Quantity'].astype(int)

# Create 'static' folder if not exists
os.makedirs("static", exist_ok=True)

# Scatter Plot: Discount vs. Order Quantity
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Discount Applied', y='Order Quantity', hue='Sales Channel')
plt.title('Discount Applied vs. Order Quantity')
plt.xlabel('Discount Rate')
plt.ylabel('Order Quantity')
plt.tight_layout()
plt.savefig("static/discount_vs_quantity.png")
plt.close()

# Binned analysis
df['Discount Bucket'] = pd.cut(df['Discount Applied'], bins=[0, 0.05, 0.10, 0.15, 0.20],
                               labels=['0-5%', '5-10%', '10-15%', '15-20%'])

avg_qty_by_discount = df.groupby('Discount Bucket')['Order Quantity'].mean().reset_index()

# Bar Plot: Average Quantity by Discount Bucket
plt.figure(figsize=(8, 5))
sns.barplot(data=avg_qty_by_discount, x='Discount Bucket', y='Order Quantity', palette='magma')
plt.title('Average Order Quantity by Discount Bucket')
plt.xlabel('Discount Bucket')
plt.ylabel('Average Quantity Ordered')
plt.tight_layout()
plt.savefig("static/avg_quantity_by_discount.png")
plt.close()

print("✅ Charts saved to static/ folder.")
