# %%
#Импорты и загрузка данных
import pandas as pd
from data_loader import get_history_data
from features import add_features
from model import train_сlassification_model
from visualization import show_graph
from backtest import run_test
# %%
df = get_history_data()
print(f"Размер данных: {df.shape}")
# %%
df.to_parquet("sber_1h_data.parquet")

# %% читаю паркует 
df = pd.read_parquet("sber_1h_data.parquet")

# %% Добавление фичей

df_featured = add_features(df)
print(df_featured.head())
# %% Модель
model, X_test, y_test, predictions = train_сlassification_model(df_featured)

# %%
cut_df = run_test(df_featured, X_test, predictions)

# %%
df_featured.columns

# %%
features = [
        'return', 'return_lag_1', 'return_lag_2', 'return_lag_3', 'return_lag_9',
        'dist_to_sma_10', 'dist_to_sma_50', 'trend_strength', 
        'volatility_norm', 'rsi', 'hour', 'day_of_week'
    ]
import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 8))
sns.heatmap(df_featured[features].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.show()

# %%
