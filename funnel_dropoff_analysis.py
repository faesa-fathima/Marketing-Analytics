import pandas as pd
import plotly.graph_objects as go

# Sample data (replace with your actual CSV path)
df = pd.read_csv("data/user_data.csv")  # Adjust path as needed

# Order of funnel stages
funnel_order = ['homepage', 'product_page', 'cart', 'checkout', 'confirmation']

# Count how many users are at each stage
stage_counts = df['stage'].value_counts().reindex(funnel_order, fill_value=0)
stage_counts = stage_counts[stage_counts > 0]  # Remove empty stages

# Create funnel chart
fig = go.Figure(go.Funnel(
    y=stage_counts.index,
    x=stage_counts.values,
    textinfo="value+percent previous"
))

fig.update_layout(title="Conversion Funnel")

# Save funnel chart as PNG
fig.write_image("static/funnel_chart.png", width=700, height=500)
