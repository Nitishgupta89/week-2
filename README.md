# Environmental Monitoring & Pollution Control — AI/ML Complete Project

This project demonstrates a fairly complete pipeline for environmental monitoring and pollution control using AI/ML.
It includes:
- Synthetic dataset generator that simulates IoT air-quality sensor streams.
- LSTM-based time-series forecasting training script (trainable).
- A Streamlit dashboard for visualization and real-time-like prediction (uses the CSV).
- Utility scripts for prediction and evaluation.

## Structure
```
environmental_ai_ml_project/
├─ data/
│  └─ synthetic_aq_data.csv
├─ src/
│  ├─ data_generator.py
│  ├─ train_lstm.py
│  ├─ predict.py
│  └─ streamlit_app.py
├─ requirements.txt
└─ README.md
```

## Quick start (local)
1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows use venv\Scripts\activate
   ```

2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

3. Generate dataset (optional, a sample CSV is included):
   ```bash
   python src/data_generator.py --out data/synthetic_aq_data.csv --days 30
   ```

4. (Optional) Train model (small dataset; for demo only):
   ```bash
   python src/train_lstm.py --data data/synthetic_aq_data.csv --model out/model.h5 --epochs 5
   ```

5. Run dashboard:
   ```bash
   streamlit run src/streamlit_app.py --server.port 8501
   ```

## Notes
- This is a demo/educational project. For production, use more realistic datasets, robust preprocessing,
  hyperparameter search, model monitoring, and deployment practices.
- The included model training script uses TensorFlow/Keras. If you don't want to install TF, skip training
  and use the CSV for exploratory analysis.