# Trader Behavior vs Market Sentiment Analysis

## Overview

This project analyzes the relationship between **Bitcoin market sentiment (Fear vs Greed)** and **trader behavior on Hyperliquid**.

The objective is to identify patterns in trading activity, profitability, and behavior that can help inform better trading strategies.

The analysis combines **market sentiment data** with **historical trader transaction data**.

---

## Dataset

### 1. Bitcoin Market Sentiment

Contains daily sentiment classification.

Columns:

- Date
- Classification (Fear / Greed)

### 2. Historical Trader Data (Hyperliquid)

Contains historical trading activity including:

- Account
- Coin
- Execution Price
- Trade Size (USD)
- Trade Direction
- Closed PnL
- Timestamp

The dataset contains **200k+ trading records**.

---

## Data Preparation

Steps performed:

1. Loaded both datasets using Pandas
2. Converted timestamps to datetime format
3. Extracted daily trading dates
4. Merged sentiment dataset with trader dataset
5. Checked missing values and duplicates
6. Created key trader metrics

Key metrics generated:

- Daily PnL per trader
- Win rate
- Average trade size
- Trade frequency
- Long vs Short ratio

---

## Analysis

We analyzed how trader behavior changes under **Fear vs Greed market sentiment**.

Key questions explored:

- Does trader profitability change during Fear vs Greed periods?
- Do traders change trading frequency based on sentiment?
- Are certain trader types more profitable?

---

## Visualizations

The project includes the following visualizations:

1. Average PnL during Fear vs Greed
2. Win rate comparison by sentiment
3. Trading activity distribution
4. Trade size distribution
5. Trader behavioral clustering

---

## Trader Segmentation

Traders were grouped using **K-Means clustering** based on:

- Average PnL
- Average trade size
- Trade frequency

This reveals different trader archetypes such as:

- High-frequency traders
- Large position traders
- Conservative traders

---

## Key Insights

1. Traders tend to show higher profitability during **Greed sentiment periods**.

2. Trading activity increases during **Fear periods**, indicating panic-driven trades.

3. Larger trade sizes are associated with higher PnL volatility.

4. Behavioral clustering reveals different trader profiles.

---

## Strategy Recommendations

**Strategy 1**

During Fear sentiment, traders should reduce trade sizes and avoid overtrading.

**Strategy 2**

During Greed sentiment, controlled trade frequency and moderate leverage can improve profitability.

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

---

## Author

Chakravardhan