import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ✅ Read properly (default delimiter = comma)
df = pd.read_csv("data/marketing_campaign_dataset.csv")

# ✅ Print actual column names for sanity check
print("✅ Columns found:", df.columns.tolist())

# ✅ Proceed with your logic
df.columns = df.columns.str.strip()  # Strip any extra spaces

# Filter only Google Ads campaigns
google_ads_df = df[df['Channel_Used'] == 'Google Ads'].copy()

# Clean Acquisition Cost
google_ads_df['Acquisition_Cost'] = google_ads_df['Acquisition_Cost'].replace(r'[$,]', '', regex=True).astype(float)

# Derived metrics
google_ads_df['CTR'] = google_ads_df['Clicks'] / google_ads_df['Impressions']
google_ads_df['CPC'] = google_ads_df['Acquisition_Cost'] / google_ads_df['Clicks']

# Save charts (you can reuse the rest from earlier)


# --- Chart 1: Top 10 Campaigns by CTR ---
top_ctr = google_ads_df.sort_values(by='CTR', ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(data=top_ctr, x='CTR', y='Company', palette='viridis')
plt.title("Top 10 Google Ads Campaigns by CTR")
plt.xlabel("Click-Through Rate")
plt.ylabel("Company")
plt.tight_layout()
plt.savefig("../charts/googleads_top_ctr.png")
plt.close()

# --- Chart 2: CPC vs Conversion Rate ---
plt.figure(figsize=(8,6))
sns.scatterplot(data=google_ads_df, x='CPC', y='Conversion_Rate', hue='Target_Audience', palette='tab10')
plt.title("CPC vs Conversion Rate (Google Ads)")
plt.xlabel("Cost Per Click")
plt.ylabel("Conversion Rate")
plt.tight_layout()
plt.savefig("../charts/googleads_cpc_vs_conversion.png")
plt.close()

# --- Chart 3: ROI by Customer Segment ---
plt.figure(figsize=(10,6))
sns.boxplot(data=google_ads_df, x='Customer_Segment', y='ROI', palette='Set2')
plt.title("ROI by Customer Segment (Google Ads)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("static/googleads_roi_by_segment.png")
plt.close()

print("✅ Google Ads campaign analysis completed. Charts saved to /charts/")
