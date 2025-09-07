"""Load model and run prediction on latest sequence from CSV (demo)."""
import argparse
import pandas as pd
import numpy as np

def latest_sequence(path, seq_len=24):
    df = pd.read_csv(path, parse_dates=['timestamp']).sort_values('timestamp')
    features = ['pm25','pm10','co','no2','so2','temperature','humidity','aqi']
    vals = df[features].values
    return vals[-seq_len:]

def main(data, model):
    try:
        import tensorflow as tf
    except:
        print("TensorFlow not installed. Prediction with saved TF model won't run.")
        return
    seq = latest_sequence(data)
    # NOTE: for simplicity we are not scaling here; in real usage use same scaler as train
    X = seq.reshape(1, seq.shape[0], seq.shape[1])
    model = tf.keras.models.load_model(model)
    pred = model.predict(X)
    print("Predicted AQI (normalized scale):", pred.flatten()[0])

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', default='../data/synthetic_aq_data.csv')
    parser.add_argument('--model', default='../out/model.h5')
    args = parser.parse_args()
    main(args.data, args.model)