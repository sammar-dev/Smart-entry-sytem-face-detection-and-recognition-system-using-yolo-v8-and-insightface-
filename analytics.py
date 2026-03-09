import streamlit as st
from database import get_records
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os
import re

SNAPSHOT_DIR = "snapshots"
PLACEHOLDER_IMG = "static/placeholder.jpg"

def sanitize_filename(name):
    return re.sub(r'[^\w\-_.]', '_', name)

def plot_stats():
    df = get_records()

    if df.empty:
        st.warning("📂 No records found. Start the system to collect data.")
        return

    st.subheader("📊 Entry & Exit Statistics")

    # Metrics
    total_entries = df[df["status"] == "IN"].shape[0]
    total_exits = df[df["status"] == "OUT"].shape[0]
    unique_people = df["name"].nunique()

    col1, col2, col3 = st.columns(3)
    col1.metric("👤 Unique People", unique_people)
    col2.metric("✅ Total Entries (IN)", total_entries)
    col3.metric("🚪 Total Exits (OUT)", total_exits)

    # Convert timestamp to datetime
    df["datetime"] = pd.to_datetime(df["timestamp"], errors="coerce")

    # Daily trend of entries and exits
    daily_counts = (
        df.groupby([df["datetime"].dt.date, "status"])
        .size()
        .unstack(fill_value=0)
        .rename(columns={"IN": "Entries", "OUT": "Exits"})
    )

    st.subheader("📅 Daily Activity Trend")
    if not daily_counts.empty:
        st.line_chart(daily_counts)
    else:
        st.info("No daily activity data to display yet.")

    # Pie chart for IN vs OUT ratio
    st.subheader("📌 IN vs OUT Ratio")
    status_counts = df["status"].dropna().value_counts()
    fig, ax = plt.subplots()
    ax.pie(
        status_counts,
        labels=status_counts.index,
        autopct='%1.1f%%',
        startangle=90,
        colors=["#4CAF50", "#F44336"]  # Green for IN, Red for OUT
    )
    ax.axis('equal')  # Equal aspect ratio
    st.pyplot(fig)

    # Latest records table with snapshots
    st.subheader("🕒 Latest 10 Records")
    latest_df = df.sort_values(by="timestamp", ascending=False).head(10).reset_index(drop=True)

    for _, row in latest_df.iterrows():
        safe_timestamp = sanitize_filename(row['timestamp'])
        snapshot_file = f"{SNAPSHOT_DIR}/{row['name']}_{safe_timestamp}.jpg"

        col1, col2 = st.columns([1, 3])
        if os.path.exists(snapshot_file):
            col1.image(snapshot_file, width=80, caption=row["name"])
        else:
            col1.image(PLACEHOLDER_IMG, width=80, caption="No Image")
        col2.markdown(f"""
            **Name:** {row['name']}  
            **Time:** {row['timestamp']}  
            **Status:** {row['status']}
        """)
