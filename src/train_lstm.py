"""Train a simple LSTM model to forecast AQI using past sensor readings.

Notes:
- This is a minimal example for demonstration. For real use, expand preprocessing,
  scale features properly, and use more data.
"""
import argparse
import os
import pandas as pd
import numpy as np

def load_data(path):
    df = pd.read_csv(path, parse_dates=['timestamp'])
    df = df.sort_values('timestamp').reset_index(drop=True)
    return df

def create_sequences(values, seq_len=24):
    X, y = [], []
    for i in range(len(values)-seq_len):
        X.append(values[i:i+seq_len])
        y.append(values[i+seq_len, -1])  # predict aqi (last column)
    return np.array(X), np.array(y)

def main(data, model_out, epochs):
    try:
        import tensorflow as tf
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import LSTM, Dense
        from tensorflow.keras.callbacks import ModelCheckpoint
    except Exception as e:
        print("TensorFlow not installed or failed to import. Install tensorflow to train the model.")
        return

    df = load_data(data)
    features = ['pm25','pm10','co','no2','so2','temperature','humidity','aqi']
    vals = df[features].values
    # simple normalization
    mean = vals.mean(axis=0)
    std = vals.std(axis=0) + 1e-6
    vals = (vals - mean) / std

    seq_len = 24
    X, y = create_sequences(vals, seq_len=seq_len)
    split = int(0.8*len(X))
    X_train, X_val = X[:split], X[split:]
    y_train, y_val = y[:split], y[split:]

    model = Sequential([
        LSTM(64, input_shape=(seq_len, X.shape[-1])),
        Dense(32, activation='relu'),
        Dense(1)
    ])
    model.compile(optimizer='adam', loss='mse', metrics=['mae'])
    os.makedirs(os.path.dirname(model_out) or '.', exist_ok=True)
    cp = ModelCheckpoint(model_out, save_best_only=True)
    model.fit(X_train, y_train, validation_data=(X_val,y_val), epochs=epochs, batch_size=32, callbacks=[cp])
    print("Training finished. Model saved to", model_out)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', default='../data/synthetic_aq_data.csv')
    parser.add_argument('--model', default='../out/model.h5')
    parser.add_argument('--epochs', type=int, default=10)
    args = parser.parse_args()
    main(args.data, args.model, args.epochs)