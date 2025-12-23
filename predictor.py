import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime

def predict_next_aqi(history_logs):
    if len(history_logs) < 5:
        return None
    start_time = history_logs[0].timestamp
    X = np.array([(log.timestamp - start_time).total_seconds() / 60 for log in history_logs]).reshape(-1, 1)
    y = np.array([log.aqi_value for log in history_logs])
    model = LinearRegression()
    model.fit(X, y)
    future_time = (history_logs[-1].timestamp - start_time).total_seconds() / 60 + 60
    prediction = model.predict([[future_time]])
    return int(prediction[0])