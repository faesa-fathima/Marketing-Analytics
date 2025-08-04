import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("data/marketing_campaign_dataset.csv")  # Replace with actual path

# Clean Acquisition Cost and ROI columns
df['Acquisition_Cost'] = df['Acquisition_Cost'].replace('[\$,]', '', regex=True).astype(float)
df['ROI'] = df['ROI'].astype(float)

# ROI by Channel
roi_by_channel = df.groupby('Channel_Used')['ROI'].mean().sort_values(ascending=False).round(2)

# Plot
plt.figure(figsize=(10, 6))
sns.barplot(x=roi_by_channel.index, y=roi_by_channel.values, palette="viridis")
plt.title("Average ROI by Marketing Channel")
plt.ylabel("ROI")
plt.xlabel("Channel")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig("static/roi_by_channel.png")
plt.close()

print("✅ ROI chart saved in 'static/roi_by_channel.png'")
print("\n📊 ROI by Channel:\n", roi_by_channel)
