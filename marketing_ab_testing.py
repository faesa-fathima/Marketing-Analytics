import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure static directory exists
os.makedirs("static", exist_ok=True)

# Load dataset
df = pd.read_csv("data/marketing_AB.csv")  # Update path if needed

# Convert 'converted' to boolean
df['converted'] = df['converted'].astype(str).str.upper() == 'TRUE'

# Basic info
print(df.head())
print(df['test group'].value_counts())
print("\nConversion Rate by Test Group:")
print(df.groupby('test group')['converted'].mean().round(4) * 100)

# 1. Total Ads Seen vs. Conversion
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x='total ads', hue='converted', bins=30, kde=True)
plt.title('Total Ads Seen vs. Conversion')
plt.xlabel('Total Ads Seen')
plt.ylabel('User Count')
plt.tight_layout()
plt.savefig('static/ads_vs_conversion.png')
plt.close()

# 2. Conversion Rate by Most Active Hour
hourly_conversion = df.groupby('most ads hour')['converted'].mean().round(4) * 100
plt.figure(figsize=(10, 5))
sns.lineplot(x=hourly_conversion.index, y=hourly_conversion.values, marker='o')
plt.title('Conversion Rate by Most Active Hour')
plt.xlabel('Hour of Day')
plt.ylabel('Conversion Rate (%)')
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()
plt.savefig('static/conversion_by_hour.png')
plt.close()

# 3. Conversion Rate by Most Active Day
day_conversion = df.groupby('most ads day')['converted'].mean().round(4) * 100
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
plt.figure(figsize=(8, 5))
sns.barplot(x=day_conversion.index, y=day_conversion.values, order=day_order)
plt.title('Conversion Rate by Most Active Day')
plt.xlabel('Day of Week')
plt.ylabel('Conversion Rate (%)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('static/conversion_by_day.png')
plt.close()
