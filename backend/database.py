import sqlite3
from datetime import datetime, timedelta

DB_NAME = "signals.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS signals (
            id TEXT PRIMARY KEY,
            symbol TEXT NOT NULL,
            action TEXT NOT NULL,
            price REAL NOT NULL,
            timestamp TEXT NOT NULL,
            received_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def is_duplicate(signal_id):
    conn = get_db()
    cutoff = (datetime.now() - timedelta(hours=24)).isoformat()
    result = conn.execute(
        'SELECT id FROM signals WHERE id = ? AND received_at > ?',
        (signal_id, cutoff)
    ).fetchone()
    conn.close()
    return result is not None

def save_signal(signal):
    conn = get_db()
    conn.execute(
        'INSERT INTO signals (id, symbol, action, price, timestamp, received_at) VALUES (?, ?, ?, ?, ?, ?)',
        (signal['id'], signal['symbol'], signal['action'], signal['price'], signal['timestamp'], datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

def get_all_signals(symbol=None):
    conn = get_db()
    
    if symbol:
        query = 'SELECT id, symbol, action, price, timestamp FROM signals WHERE symbol = ? ORDER BY timestamp DESC'
        params = [symbol]
    else:
        query = 'SELECT id, symbol, action, price, timestamp FROM signals ORDER BY timestamp DESC'
        params = []
    
    results = conn.execute(query, params).fetchall()
    conn.close()
    return [dict(row) for row in results]