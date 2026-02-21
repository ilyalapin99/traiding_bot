from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import matplotlib.pyplot as plt

def train_сlassification_model(df):
    df = df.copy()

    #Target
    df['target'] = (df['close'].shift(-1) > df['close']).astype(int)
    df.dropna(inplace=True)

    #features
    features = ['return', 'sma_10', 'sma_50', 'volatility', 'rsi', 'hour', 'day_of_week']
    X = df[features]
    y = df['target']

    #train-test-data
    split_idx = int(len(df)*0.8)
    X_train, X_test = X.iloc[:split_idx], X.iloc[split_idx:]
    y_train, y_test = y.iloc[:split_idx], y.iloc[split_idx:]
    print(f"Размер обучающей выборки {len(X_train)}")
    print(f"Размер тестовой выборки {len(X_test)}")

    #train
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=5,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    #predict
    predictions = model.predict(X_test)

    #result
    print("###      Results      ###")
    print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
    print("\nОтчет по классификации:")
    print(classification_report(y_test, predictions))
    
    #features importance
    importances = model.feature_importances_
    plt.figure(figsize=(15, 6))
    plt.bar(features, importances, color='teal')
    plt.title("Feature Importance")
    plt.ylabel("Важность")
    plt.show()

    return model, X_test, y_test, predictions

if __name__ == "__main__":
    pass