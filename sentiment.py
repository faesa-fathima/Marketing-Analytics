import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob
from wordcloud import WordCloud
import os
import re

# Load dataset
df = pd.read_csv("data/Dataset - Test.csv")

# Clean tweet text
def clean_tweet(text):
    text = re.sub(r"http\S+", "", text)      # remove links
    text = re.sub(r"@\w+", "", text)         # remove mentions
    text = re.sub(r"[^\w\s#]", "", text)     # remove punctuation except hashtags
    return text.strip()

df['cleaned'] = df['Tweet'].astype(str).apply(clean_tweet)

# Get polarity using TextBlob
df['polarity'] = df['cleaned'].apply(lambda x: TextBlob(x).sentiment.polarity)

# Classify sentiment
def get_sentiment(p):
    if p > 0.1:
        return 'Positive'
    elif p < -0.1:
        return 'Negative'
    else:
        return 'Neutral'

df['sentiment'] = df['polarity'].apply(get_sentiment)

# Create output folder if it doesn't exist
os.makedirs("static", exist_ok=True)

# Plot sentiment distribution
plt.figure(figsize=(6, 4))
df['sentiment'].value_counts().reindex(['Positive', 'Neutral', 'Negative']).plot(
    kind='bar', color=['green', 'gray', 'red'])
plt.title("Tweet Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Tweet Count")
plt.tight_layout()
plt.savefig("static/sentiment_distribution.png")
plt.close()

# Generate word clouds per sentiment
for sentiment in ['Positive', 'Neutral', 'Negative']:
    text = " ".join(df[df['sentiment'] == sentiment]['cleaned'])
    if text.strip():  # Only generate if non-empty
        wc = WordCloud(width=600, height=400, background_color="white").generate(text)
        wc.to_file(f"static/{sentiment.lower()}_wordcloud.png")
    else:
        print(f"⚠️ Skipping {sentiment} word cloud: No matching tweets.")

print("✅ Sentiment chart + word clouds saved in static/ folder.")
