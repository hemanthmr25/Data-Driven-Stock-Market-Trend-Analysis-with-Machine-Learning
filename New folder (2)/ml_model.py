from sklearn.ensemble import RandomForestRegressor

def train_predict_model(df):
    df = df.dropna()

    X = df[['MA50', 'MA200', 'Volatility']]
    y = df['Close']

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
    model.fit(X, y)

    prediction = model.predict(X.tail(1))[0]
    return prediction
