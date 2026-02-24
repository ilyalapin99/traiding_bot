import lightgbm as lgb
from sklearn.metrics import classification_report, accuracy_score
import matplotlib.pyplot as plt

def train_сlassification_model(df, commission=0.0005, threshold=0.68):
    df = df.copy()
    #Доходность следующего часа 
    df['future_return'] = df['close'].shift(-1) / df['close'] - 1

    #Минимальный профит
    min_profit = commission * 3

    #Target
    df['target'] = (df['future_return'] > min_profit).astype(int)
    df.dropna(inplace=True)

    #features
    features = [
        'return', 'return_lag_1', 'return_lag_2', 'return_lag_3', 'return_lag_9',
        'dist_to_sma_10', 'dist_to_sma_50', 'trend_strength', 
        'volatility_norm', 'rsi', 'hour', 'day_of_week'
    ]
    X = df[features]
    y = df['target']

    #train-test-data
    split_idx = int(len(df)*0.8)
    X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
    y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]
    print(f"Размер обучающей выборки {len(X_train)}")
    print(f"Размер тестовой выборки {len(X_test)}")
    print(f"Баланс классов(процент единиц) {y_train.mean()*100:.2f}%")

    #train
    model = lgb.LGBMClassifier(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.05,
        random_state=42,
        n_jobs=-1,
        class_weight='balanced',
        verbose=-1
    )
    model.fit(X_train, y_train)

    #predict
    probabilities = model.predict_proba(X_test)[:, 1]
    predictions = (probabilities > threshold).astype(int)

    #result
    print("###      Results      ###")
    print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
    print(f"Количество сделок (единиц): {predictions.sum()}")
    print("\nОтчет по классификации:")
    print(classification_report(y_test, predictions))
    
    #features importance
    importances = model.feature_importances_
    plt.figure(figsize=(15, 6))
    plt.bar(features, importances, color='teal')
    plt.title("Feature Importance")
    plt.ylabel("Важность")
    plt.show()

    # State of model
    print(f"Максимальная уверенность модели на тесте: {probabilities.max():.2f}")
    print(f"Средняя уверенность модели на тесте: {probabilities.mean():.2f}")
    
    return model, X_test, y_test, predictions

if __name__ == "__main__":
    pass