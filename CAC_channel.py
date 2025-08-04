import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("data/marketing_campaign_dataset.csv")  # Update path if needed

# Clean Acquisition_Cost column
df['Acquisition_Cost'] = df['Acquisition_Cost'].replace('[\$,]', '', regex=True).astype(float)

# CAC by Channel
cac_by_channel = df.groupby('Channel_Used')['Acquisition_Cost'].mean().sort_values().round(2)

# Plot
plt.figure(figsize=(10, 6))
sns.barplot(x=cac_by_channel.index, y=cac_by_channel.values, palette="viridis")
plt.title("Average Customer Acquisition Cost (CAC) by Channel")
plt.ylabel("Acquisition Cost ($)")
plt.xlabel("Channel")
plt.xticks(rotation=45)
plt.tight_layout()

# Save the chart
plt.savefig("static/cac_by_channel.png")
plt.close()

print("✅ CAC chart saved to 'static/cac_by_channel.png'")
print("\n📉 CAC by Channel:\n", cac_by_channel)
