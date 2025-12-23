import pandas as pd

def load_data():
    df = pd.read_csv("nifty_histoical.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    df.sort_values("Date", inplace=True)
    return df

def add_indicators(df):
    df['MA50'] = df['Close'].rolling(50).mean()
    df['MA200'] = df['Close'].rolling(200).mean()
    df['Returns'] = df['Close'].pct_change()
    df['Volatility'] = df['Returns'].rolling(30).std()
    return df

def detect_market_phase(df):
    if df['MA50'].iloc[-1] > df['MA200'].iloc[-1]:
        return "Uptrend (Bullish Market)"
    elif df['MA50'].iloc[-1] < df['MA200'].iloc[-1]:
        return "Downtrend (Bearish Market)"
    else:
        return "Accumulation / Sideways Market"
