import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("data/US_Regional_Sales_Data.csv")

# Filter relevant columns
basket_df = df[['OrderNumber', '_ProductID']]

# Group by Order and create product lists per order
grouped = basket_df.groupby('OrderNumber')['_ProductID'].apply(list)

# One-hot encode for market basket analysis
te = TransactionEncoder()
te_ary = te.fit(grouped).transform(grouped)
df_basket = pd.DataFrame(te_ary, columns=te.columns_)

# Run Apriori to find frequent itemsets
frequent_itemsets = apriori(df_basket, min_support=0.02, use_colnames=True)

# Generate association rules
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)

# Sort by confidence
rules = rules.sort_values(by="confidence", ascending=False)

# Save top 10 rules as image
os.makedirs("static", exist_ok=True)
plt.figure(figsize=(10, 6))
sns.barplot(data=rules.head(10), x='confidence', y=rules.head(10)['antecedents'].astype(str) + " → " + rules.head(10)['consequents'].astype(str))
plt.title("Top 10 Product Bundles (Confidence)")
plt.xlabel("Confidence")
plt.ylabel("Rule")
plt.tight_layout()
plt.savefig("static/market_basket_rules.png")
plt.close()

print("✅ Market Basket chart saved as 'static/market_basket_rules.png'")
