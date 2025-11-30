import sqlite3
import pandas as pd
import os

def export_to_excel():
    db_path = "eco_route.db"
    if not os.path.exists(db_path):
        print("Database not found. Run the app first.")
        return

    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query("SELECT * FROM shipments", conn)
    conn.close()
    
    output_file = "eco_route_export.xlsx"
    df.to_excel(output_file, index=False)
    print(f"Data exported to {output_file}")

if __name__ == "__main__":
    export_to_excel()