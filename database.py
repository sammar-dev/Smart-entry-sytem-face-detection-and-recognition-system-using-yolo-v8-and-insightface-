import sqlite3
import pandas as pd
from io import StringIO
import cv2
import os
from datetime import datetime

DB_PATH = "logs/entry_logs.db"
SNAPSHOT_DIR = "snapshots"
UNKNOWN_DIR = os.path.join(SNAPSHOT_DIR, "unknown")
LOGS_DIR = "logs"

# Ensure necessary directories exist
os.makedirs(SNAPSHOT_DIR, exist_ok=True)
os.makedirs(UNKNOWN_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

def create_table():
    """
    Create the records table if it does not exist.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    status TEXT NOT NULL,
                    UNIQUE(name, timestamp, status)
                )
            ''')
        print("[INFO] Database initialized and table ensured.")
    except Exception as e:
        print(f"[ERROR] Failed to create table: {e}")

create_table()

def insert_record(name, timestamp, status, image, is_unknown=False):
    """
    Insert a new record into the database and save the snapshot image.

    Args:
        name (str): Name of the person or "Unknown"
        timestamp (str): Timestamp string
        status (str): "IN" or "OUT"
        image (numpy.ndarray): Snapshot image
        is_unknown (bool): True if the face is unknown
    """
    try:
        # Insert record into DB
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT OR IGNORE INTO records (name, timestamp, status) VALUES (?, ?, ?)",
                (name, timestamp, status)
            )
        print(f"[INFO] Record inserted: {name}, {timestamp}, {status}")

        # Save snapshot image with sanitized timestamp
        sanitized_time = timestamp.replace(':', '-').replace(' ', '_')
        filename = f"{name}_{sanitized_time}.jpg"
        save_dir = UNKNOWN_DIR if is_unknown else SNAPSHOT_DIR
        image_path = os.path.join(save_dir, filename)
        cv2.imwrite(image_path, image)
        print(f"[INFO] Snapshot saved: {image_path}")

        # Log unknown face
        if is_unknown:
            log_unknown_face(name, image_path)

    except Exception as e:
        print(f"[ERROR] Failed to insert record or save image: {e}")

def log_unknown_face(name, image_path):
    """
    Log unknown face details to a logfile.
    """
    log_file = os.path.join(LOGS_DIR, "unknown_faces.log")
    try:
        with open(log_file, "a") as f:
            log_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{log_time}, {name}, {image_path}\n")
        print(f"[ALERT] Unknown face logged: {name} at {log_time}")
    except Exception as e:
        print(f"[ERROR] Failed to log unknown face: {e}")

def get_records():
    """
    Fetch all records from the database as a Pandas DataFrame.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            df = pd.read_sql_query("SELECT * FROM records ORDER BY timestamp DESC", conn)
        return df
    except Exception as e:
        print(f"[ERROR] Failed to fetch records: {e}")
        return pd.DataFrame()

def export_records_csv(df=None):
    """
    Export records to CSV.
    If df is provided, use it; otherwise fetch all records from DB.
    """
    if df is None:
        df = get_records()  # fetch all from DB
    csv_data = df.to_csv(index=False).encode('utf-8')
    return csv_data

