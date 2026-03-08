import sqlite3
from datetime import datetime

DB_NAME = 'water_tracker.db'

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS water_intake (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            intake_amount REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Fixed indentation: This is now its own function
def log_intake(user_id, intake_ml):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    timestamp = datetime.now().isoformat()
    cursor.execute('''
        INSERT INTO water_intake (user_id, intake_amount, timestamp)
        VALUES (?, ?, ?)
    ''', (user_id, intake_ml, timestamp))
    conn.commit()
    conn.close()

# Fixed indentation: This is now its own function
def get_intake_history(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT intake_amount, timestamp FROM water_intake
        WHERE user_id = ?
        ORDER BY timestamp DESC
    ''', (user_id,))
    history = cursor.fetchall()
    conn.close()
    return history

# Initialize the database
create_table()

# Example of how to use it:
# log_intake("user123", 250)
# print(get_intake_history("user123"))