import numpy as np
import pandas as pd
import talib
import matplotlib.pyplot as plt
from datetime import datetime
import matplotlib.dates as mdates

# Sample data generation (Replace this with actual data fetching logic)
def get_data():
    # This is a placeholder. Replace it with actual data fetch logic.
    dates = pd.date_range(start='2023-01-01', periods=100, freq='D')
    data = {
        'Date': dates,
        'Open': np.random.uniform(low=1800, high=2000, size=len(dates)),
        'High': np.random.uniform(low=1800, high=2000, size=len(dates)),
        'Low': np.random.uniform(low=1800, high=2000, size=len(dates)),
        'Close': np.random.uniform(low=1800, high=2000, size=len(dates)),
    }
    df = pd.DataFrame(data)
    df.set_index('Date', inplace=True)
    return df

# Calculate support and resistance levels
def calculate_support_resistance(df):
    df['Support'] = df['Low'].rolling(window=14).min()
    df['Resistance'] = df['High'].rolling(window=14).max()
    return df

# Generate buy/sell signals
def generate_signals(df):
    df['Signal'] = 0
    df.loc[(df['Close'] > df['Resistance']), 'Signal'] = 1  # Buy Signal
    df.loc[(df['Close'] < df['Support']), 'Signal'] = -1  # Sell Signal
    return df

# Plot the data
def plot_data(df):
    plt.figure(figsize=(14, 7))

    plt.plot(df.index, df['Close'], label='Close Price', color='blue', alpha=0.5)
    plt.plot(df.index, df['Support'], label='Support Level', color='green', linestyle='--', alpha=0.5)
    plt.plot(df.index, df['Resistance'], label='Resistance Level', color='red', linestyle='--', alpha=0.5)

    buy_signals = df[df['Signal'] == 1]
    sell_signals = df[df['Signal'] == -1]

    plt.scatter(buy_signals.index, buy_signals['Close'], marker='^', color='green', label='Buy Signal', s=100)
    plt.scatter(sell_signals.index, sell_signals['Close'], marker='v', color='red', label='Sell Signal', s=100)

    plt.title('XAU/USD Trading Signals and Levels')
    pl
