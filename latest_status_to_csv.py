import sqlite3
import pandas as pd

DB_PATH = "data_base.db"

def main():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query ("SELECT * FROM latest_status", conn)
    conn.close()
    df.to_csv("latest_status.csv", index = False)
    print("latest_status.csv created successful.")

if __name__ == "__main__":
    main()