# scripts/social_media_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load data


df = pd.read_csv("data/Social_Media_Advertising.csv")

# Clean Acquisition_Cost (remove $ sign, convert to float)
df['Acquisition_Cost'] = df['Acquisition_Cost'].replace('[\\$,]', '', regex=True).astype(float)


# Create derived metrics
df['CTR'] = df['Clicks'] / df['Impressions']
df['CPC'] = df['Acquisition_Cost'] / df['Clicks']

# --- Visualization 1: CTR by Channel ---
plt.figure(figsize=(8,5))
sns.barplot(data=df, x='Channel_Used', y='CTR', palette='Set2')
plt.title("Click-Through Rate (CTR) by Social Media Channel")
plt.ylabel("CTR")
plt.xlabel("Channel")
plt.tight_layout()
os.makedirs("../charts", exist_ok=True)
plt.savefig("../charts/ctr_by_channel.png")
plt.close()

# --- Visualization 2: ROI by Campaign Goal ---
plt.figure(figsize=(8,5))
sns.barplot(data=df, x='Campaign_Goal', y='ROI', palette='Set3')
plt.title("ROI by Campaign Goal")
plt.ylabel("ROI")
plt.xlabel("Campaign Goal")
plt.tight_layout()
plt.savefig("../charts/roi_by_goal.png")
plt.close()

# --- Visualization 3: Engagement Score by Customer Segment ---
plt.figure(figsize=(8,5))
sns.boxplot(data=df, x='Customer_Segment', y='Engagement_Score', palette='coolwarm')
plt.title("Engagement Score by Customer Segment")
plt.ylabel("Engagement Score")
plt.xlabel("Customer Segment")
plt.tight_layout()
plt.savefig("static/engagement_by_segment.png")
plt.close()

print("Analysis completed. Charts saved in '../charts/'")
