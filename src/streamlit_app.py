import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
st.set_page_config(page_title='Env - AI/ML Monitoring', layout='wide')

DATA_PATH = os.path.join('..','data','synthetic_aq_data.csv') if os.path.exists(os.path.join('..','data','synthetic_aq_data.csv')) else os.path.join('data','synthetic_aq_data.csv')

st.title('Environmental Monitoring & Pollution Control — Demo Dashboard')

st.markdown('This is a demo dashboard using synthetic data. For real deployment, connect to live IoT feeds or APIs.')

uploaded = st.file_uploader("Upload CSV (optional)", type='csv')
if uploaded is not None:
    df = pd.read_csv(uploaded, parse_dates=['timestamp'])
else:
    df = pd.read_csv(DATA_PATH, parse_dates=['timestamp'])

st.sidebar.header('Controls')
hours = st.sidebar.slider('Hours to show', min_value=24, max_value=24*7, value=48)
show_cols = st.sidebar.multiselect('Columns', ['pm25','pm10','co','no2','so2','temperature','humidity','aqi'], default=['pm25','aqi'])

df = df.sort_values('timestamp').reset_index(drop=True)
df_plot = df.tail(hours)

st.subheader('Recent Sensor Readings')
st.dataframe(df_plot[['timestamp'] + show_cols].reset_index(drop=True))

st.subheader('Time Series')
for col in show_cols:
    fig, ax = plt.subplots()
    ax.plot(df_plot['timestamp'], df_plot[col])
    ax.set_title(col)
    st.pyplot(fig)

st.subheader('AQI Categories (simple rules)')
def category(aqi):
    if aqi <=50: return 'Safe'
    if aqi<=100: return 'Moderate'
    return 'Hazardous'

df['category'] = df['aqi'].apply(category)
st.write(df['category'].value_counts())

st.subheader('Control Recommendations (Demo)')
latest = df.iloc[-1]
st.write(f"Latest AQI: **{latest['aqi']}** → **{category(latest['aqi'])}**")
if latest['aqi']>100:
    st.warning("AQI is high. Recommended actions: Issue public alert, restrict heavy vehicles, inspect industrial emissions.")
elif latest['aqi']>50:
    st.info("AQI moderate. Recommend masks for vulnerable groups and limit outdoor strenuous activity.")
else:
    st.success("AQI is safe.")

st.markdown('---')
st.markdown('**Notes:** This demo does not include a deployed ML model by default. Use `src/train_lstm.py` to train a model and `src/predict.py` to run predictions.')