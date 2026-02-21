import pandas_ta_classic as ta
import pandas as pd
def add_features(df):
    df = df.copy()
    # Return
    df['return'] = df['close'].pct_change()
    
    #Past Memory
    for i in [1, 2, 3, 9]:
        df[f'return_lag_{i}'] = df['return'].shift(i)

    # Simple Moving Average
    df['sma_10'] = df['close'].rolling(window=10).mean()
    df['sma_50'] = df['close'].rolling(window=50).mean()

    # Distance to SMA
    df['dist_to_sma_10'] = df['close'] / df['sma_10'] - 1
    df['dist_to_sma_50'] = df['close'] / df['sma_50'] - 1

    # Направление и сила тренда (аналог MACD)
    df['trend_strength'] = df['sma_10'] / df['sma_50'] - 1
    
    # Volatility
    high_low = df['high'] - df['low']
    high_close = (df['high'] - df['close'].shift()).abs()
    low_close = (df['low'] - df['close'].shift()).abs()
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    df['atr_14'] = tr.rolling(14).mean()
    df['volatility_norm'] = df['atr_14'] / df['close']

    # Relative Strength Index
    df['rsi'] = ta.rsi(df['close'], length=14)

    # time feature
    df['hour'] = df.index.hour
    df['day_of_week'] = df.index.dayofweek

    df.dropna(inplace=True)
    return df

if __name__ == "__main__":
    pass
