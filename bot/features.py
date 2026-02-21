import pandas_ta_classic as ta

def add_features(df):
    df = df.copy()
    # Return
    df['return'] = df['close'].pct_change()
    
    # Simple Moving Average
    df['sma_10'] = df['close'].rolling(window=10).mean()
    df['sma_50'] = df['close'].rolling(window=50).mean()

    # Volatility
    df['volatility'] = df['high'] - df['low']

    # Relative Strength Index
    df['rsi'] = ta.rsi(df['close'], length=14)

    # time feature
    df['hour'] = df.index.hour
    df['day_of_week'] = df.index.dayofweek

    df.dropna(inplace=True)
    return df

if __name__ == "__main__":
    pass
