import os
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime, timedelta, UTC
from tqdm import tqdm
#T-BANK
from tinkoff.invest import Client, CandleInterval
from tinkoff.invest.utils import now

#Загружаю токен
load_dotenv("my_token.env")
TOKEN = os.getenv("MY_SECRET_TOKEN")

# Константы
FIGI_SBER = "BBG004730N88"
YEARS_BACK = 5
INTERVAL = CandleInterval.CANDLE_INTERVAL_HOUR

def quotation_to_float(quotation) -> float:
    return quotation.units + quotation.nano / 1e9

def get_history_data():
    start_date = now() - timedelta(days=YEARS_BACK * 365)

    with Client(TOKEN) as client:
        candles_generator = client.get_all_candles(
            figi=FIGI_SBER,
            from_=start_date,
            to=now(),
            interval=INTERVAL
        )

        data = []

        for candle in tqdm(candles_generator):
            data.append({
                "time": candle.time,
                "open": quotation_to_float(candle.open),
                "high": quotation_to_float(candle.high),
                "low": quotation_to_float(candle.low),
                "close": quotation_to_float(candle.close),
                "volume":candle.volume,
                "is_complete": candle.is_complete
            })
    #DataFrame
    df = pd.DataFrame(data)
    # Time Series
    df['time'] = pd.to_datetime(df['time'])
    df.set_index('time', inplace=True)
    df = df[df['is_complete'] == True].drop(columns=['is_complete'])
    return df

if __name__ == "__main__":
    
    pass

