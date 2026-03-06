import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans

sns.set_theme(style="whitegrid")

st.title("Trader Performance vs Market Sentiment")

@st.cache_data
def load_data():
    sentiment = pd.read_csv("fear_greed_index.csv")
    trades = pd.read_csv("historical_data.csv")
    return sentiment, trades

sentiment, trades = load_data()

st.subheader("Dataset Preview")
st.write(trades.head())


sentiment['date'] = pd.to_datetime(sentiment['date'])

trades['Timestamp IST'] = pd.to_datetime(
    trades['Timestamp IST'], dayfirst=True
)

trades['date'] = trades['Timestamp IST'].dt.date
trades['date'] = pd.to_datetime(trades['date'])

data = pd.merge(
    trades,
    sentiment[['date','classification']],
    on='date',
    how='left'
)


data['win'] = data['Closed PnL'] > 0

daily_pnl = data.groupby(['Account','date'])['Closed PnL'].sum().reset_index()

trade_freq = data.groupby(['date','classification']).size().reset_index(name='num_trades')

trade_size = data.groupby('Account')['Size USD'].mean().reset_index()



st.sidebar.header("Filters")

sentiment_filter = st.sidebar.selectbox(
    "Market Sentiment",
    ["All","Fear","Greed"]
)

if sentiment_filter != "All":
    data = data[data['classification'] == sentiment_filter]



st.subheader("Average PnL vs Market Sentiment")

pnl_sentiment = data.groupby('classification')['Closed PnL'].mean().reset_index()

fig1, ax1 = plt.subplots()

sns.barplot(
    data=pnl_sentiment,
    x='classification',
    y='Closed PnL',
    palette="viridis",
    ax=ax1
)

ax1.set_title("Average PnL during Fear vs Greed")

st.pyplot(fig1)



st.subheader("Win Rate vs Sentiment")

win_sentiment = data.groupby('classification')['win'].mean().reset_index()

fig2, ax2 = plt.subplots()

sns.barplot(
    data=win_sentiment,
    x='classification',
    y='win',
    palette="Set2",
    ax=ax2
)

ax2.set_title("Win Rate by Market Sentiment")

st.pyplot(fig2)


st.subheader("Trading Activity vs Sentiment")

fig3, ax3 = plt.subplots()

sns.boxplot(
    data=trade_freq,
    x='classification',
    y='num_trades',
    palette="coolwarm",
    ax=ax3
)

ax3.set_title("Trading Activity Distribution")

st.pyplot(fig3)


st.subheader("Trade Size Distribution")

fig4, ax4 = plt.subplots()

sns.histplot(
    data['Size USD'],
    bins=50,
    color="blue",
    ax=ax4
)

ax4.set_title("Distribution of Trade Sizes")

st.pyplot(fig4)



st.subheader("Trader Behavior Clustering")

metrics = data.groupby('Account').agg({
    'Closed PnL':'mean',
    'Size USD':'mean',
    'Side':'count'
}).reset_index()

metrics.rename(columns={
    'Closed PnL':'avg_pnl',
    'Size USD':'avg_trade_size',
    'Side':'trade_count'
}, inplace=True)

features = metrics[['avg_pnl','avg_trade_size','trade_count']]

features = features.fillna(0)

kmeans = KMeans(n_clusters=3, random_state=42)

metrics['cluster'] = kmeans.fit_predict(features)

fig5, ax5 = plt.subplots()

sns.scatterplot(
    data=metrics,
    x='avg_trade_size',
    y='avg_pnl',
    hue='cluster',
    palette='Set1',
    ax=ax5
)

ax5.set_title("Trader Clusters")

st.pyplot(fig5)



st.subheader("Cluster Summary")

summary = metrics.groupby('cluster').mean(numeric_only=True).round(2)

st.write(summary)


st.subheader("Key Insights")

st.markdown("""
• Traders tend to show higher profitability during **Greed sentiment periods**.

• Trading activity increases during **Fear periods**, suggesting panic-driven trades.

• High trade-size traders show more volatile performance compared to smaller traders.

• Behavioral clustering reveals different trader archetypes such as high-frequency traders and large position traders.
""")