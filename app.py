from flask import Flask, render_template

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Sentiment Analysis Page
@app.route('/sentiment')
def sentiment():
    image_files = [
        'positive_wordcloud.png',
        'neutral_wordcloud.png',
        'negative_wordcloud.png',
        'sentiment_distribution.png'
    ]
    return render_template('sentiment.html', image_files=image_files)

# Product Recommendation Page
@app.route('/recommend')
def recommend():
    return render_template('recommend.html', image_file='discount_vs_quantity.png')

# Revenue Impact of Discounts Page
@app.route('/revenue')
def revenue():
    return render_template('revenue.html', image_file='avg_quantity_by_discount.png')

# YouTube Ads Dashboard Page
@app.route('/youtube')
def youtube():
    return render_template('youtube.html', image_file='ads_vs_conversion.png')

# ROI by Channel Page
@app.route('/roi')
def roi():
    return render_template('roi.html', image_file='roi_by_channel.png')

# Email A/B Testing Page
@app.route('/abtest')
def abtest():
    image_files = [
        'ads_vs_conversion.png',
        'conversion_by_day.png',
        'conversion_by_hour.png'
    ]
    return render_template('abtest.html', image_files=image_files)

# CAC Page (Added if needed)
@app.route('/cac')
def cac():
    return render_template('cac.html', image_file='cac_by_channel.png')

if __name__ == '__main__':
    app.run(debug=True)
