import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "eco_route.db"

def init_db():
    """Initialize the local SQLite database with schema."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # Shipment History Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS shipments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            origin TEXT,
            destination TEXT,
            vehicle_type TEXT,
            distance_km REAL,
            predicted_co2_kg REAL,
            selected_mode TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_shipment(origin, dest, vehicle, dist, co2, mode):
    """Log a planned route."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT INTO shipments (timestamp, origin, destination, vehicle_type, distance_km, predicted_co2_kg, selected_mode)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (datetime.now().isoformat(), origin, dest, vehicle, dist, co2, mode))
    conn.commit()
    conn.close()

def get_all_shipments():
    """Retrieve history for analysis."""
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM shipments", conn)
    conn.close()
    return df