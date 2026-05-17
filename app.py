import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Call Log Analyzer", layout="wide")

st.title("📊 Call Log Analysis Dashboard")

# Upload file
uploaded_file = st.file_uploader("Upload Call Log Excel File", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower()

    # Create datetime
    if 'date' in df.columns and 'time' in df.columns:
        df['datetime'] = pd.to_datetime(df['date'].astype(str) + ' ' + df['time'].astype(str), errors='coerce')
    
    df['hour'] = df['datetime'].dt.hour

    # -------------------------------
    # Active Hours
    # -------------------------------
    st.subheader("⏰ Active Hours")
    active_hours = df['hour'].value_counts().sort_index()
    st.bar_chart(active_hours)

    # -------------------------------
    # Frequent Numbers
    # -------------------------------
    if 'number' in df.columns:
        st.subheader("📞 Frequently Called Numbers")
        top_numbers = df['number'].value_counts().head(10)
        st.dataframe(top_numbers)

    # -------------------------------
    # Location Analysis
    # -------------------------------
    if 'location' in df.columns:
        st.subheader("📍 Location Analysis")
        location_counts = df['location'].value_counts()
        st.dataframe(location_counts)

    # -------------------------------
    # Suspicious Activity
    # -------------------------------
    st.subheader("⚠️ Suspicious Activity")

    suspicious = pd.DataFrame()

    # Odd hours (0–5 AM)
    suspicious_hours = df[(df['hour'] >= 0) & (df['hour'] <= 5)]

    # Short calls
    if 'duration(sec)' in df.columns:
        suspicious_short = df[df['duration(sec)'] < 10]
    else:
        suspicious_short = pd.DataFrame()

    suspicious = pd.concat([suspicious_hours, suspicious_short]).drop_duplicates()

    st.dataframe(suspicious)

    # -------------------------------
    # Graph Plot
    # -------------------------------
    st.subheader("📈 Active Hours Graph")

    fig, ax = plt.subplots()
    active_hours.plot(kind='bar', ax=ax)
    ax.set_title("Call Activity by Hour")
    ax.set_xlabel("Hour")
    ax.set_ylabel("Calls")

    st.pyplot(fig)

else:
    st.info("👆 Upload an Excel file to begin analysis")