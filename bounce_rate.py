import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/online_shoppers_intention.csv")

# Ensure correct types
df['BounceRates'] = df['BounceRates'].astype(float)
df['ExitRates'] = df['ExitRates'].astype(float)
df['Revenue'] = df['Revenue'].astype(bool)

# Create static/ folder if not exists
os.makedirs("static", exist_ok=True)

# 1. Overall bounce rate
avg_bounce = df['BounceRates'].mean() * 100
print(f"Overall Bounce Rate: {avg_bounce:.2f}%")

# 2. Bounce rate by Visitor Type
visitor_bounce = df.groupby('VisitorType')['BounceRates'].mean().sort_values(ascending=False) * 100
plt.figure(figsize=(8, 5))
sns.barplot(x=visitor_bounce.index, y=visitor_bounce.values, palette="rocket")
plt.title("Bounce Rate by Visitor Type")
plt.ylabel("Bounce Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("static/bounce_by_visitor_type.png")
plt.close()

# 3. Bounce rate by Month
month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'June', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
df['Month'] = pd.Categorical(df['Month'], categories=month_order, ordered=True)
monthly_bounce = df.groupby('Month')['BounceRates'].mean().sort_index() * 100

plt.figure(figsize=(10, 5))
sns.lineplot(x=monthly_bounce.index, y=monthly_bounce.values, marker='o')
plt.title("Bounce Rate by Month")
plt.ylabel("Bounce Rate (%)")
plt.xlabel("Month")
plt.grid(True)
plt.tight_layout()
plt.savefig("static/bounce_by_month.png")
plt.close()

# 4. Bounce rate by Operating System
os_bounce = df.groupby('OperatingSystems')['BounceRates'].mean().sort_values(ascending=False) * 100
plt.figure(figsize=(8, 5))
sns.barplot(x=os_bounce.index.astype(str), y=os_bounce.values, palette="Blues_r")
plt.title("Bounce Rate by Operating System")
plt.ylabel("Bounce Rate (%)")
plt.xlabel("Operating System")
plt.tight_layout()
plt.savefig("static/bounce_by_os.png")
plt.close()

# 5. Bounce rate by Traffic Type
traffic_bounce = df.groupby('TrafficType')['BounceRates'].mean().sort_values(ascending=False) * 100
plt.figure(figsize=(10, 6))
sns.barplot(x=traffic_bounce.index.astype(str), y=traffic_bounce.values, palette="mako")
plt.title("Bounce Rate by Traffic Type")
plt.ylabel("Bounce Rate (%)")
plt.xlabel("Traffic Source")
plt.tight_layout()
plt.savefig("static/bounce_by_traffic.png")
plt.close()
