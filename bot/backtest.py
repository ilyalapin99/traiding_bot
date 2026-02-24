import matplotlib.pyplot as plt

def run_test(df_original, X_test, predictions, commission=0.0005, stop_loss=0.01):
    print("<<<RUN TEST>>>")
    #SREZ
    cut_df = df_original.loc[X_test.index].copy()

    #Add predictions
    cut_df['predictions'] = predictions

    #Add commisssion
    cut_df['next_hour_return'] = cut_df['close'].pct_change().shift(-1)
    cut_df['strategy_return'] = cut_df['predictions'] * cut_df['next_hour_return']
    cut_df['position_change'] = cut_df['predictions'].diff().abs()
    cut_df.loc[cut_df['position_change'] == 1, 'strategy_return'] -= commission
    cut_df.dropna(inplace=True)
    
    #difficult procent
    cut_df['cummulative_market'] = (1 + cut_df['next_hour_return']).cumprod()
    cut_df['cummulative_strategy'] = (1 + cut_df['strategy_return']).cumprod()

    #result
    market_profit_pct = (cut_df['cummulative_market'].iloc[-1] - 1) * 100
    strategy_profit_pct = (cut_df['cummulative_strategy'].iloc[-1] - 1) * 100

    print(f"Доходность рынка: {market_profit_pct:.2f}%")
    print(f"Доходность бота с учетом комиссии: {strategy_profit_pct:.2f}%")

    #graph
    plt.figure(figsize=(15, 6))
    plt.plot(cut_df.index, cut_df['cummulative_market'], label=f'Рынок({market_profit_pct:.1f}%)', color='gray', alpha=0.7)
    plt.plot(cut_df.index, cut_df['cummulative_strategy'], label=f'Бот({strategy_profit_pct:.1f}%)', color='green', linewidth=2)
    plt.title("Результаты Бот & Рынок")
    plt.xlabel("Дата")
    plt.ylabel("Рост депозита")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()
    return cut_df

if __name__ == "__main__":
    pass