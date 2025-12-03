import pandas as pd
import sqlite3
import glob

DB_PATH = "data_base.db"

daily = '/Users/dragosradu/Downloads/final_task/data/daily_2025*.csv'
monthly = '/Users/dragosradu/Downloads/final_task/data/monthly_2025*.csv'

def connect_to_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def load_accounts(conn):
    df = pd.read_csv('/Users/dragosradu/Downloads/final_task/data/accounts.csv')

    df.dropna(subset=['account_id', 'name'])

    df.to_sql("accounts", conn, if_exists="append", index=False)
    print(f"{len(df)} rows inserted into accounts table")

def load_daily_status(conn):
    files = sorted(glob.glob(daily))

    for path in files:
        df = pd.read_csv(path)

        df = df.rename(columns={"account": "account_id"})
        df = df.dropna(subset=["account_id", "queue", "status", "changed_datetime"])
       

        df.to_sql("daily_status", conn, if_exists="append", index = False)
        print(f"{len(df)} rows inserted into daily_status table")

def load_monthly_status(conn):
    files = sorted(glob.glob(monthly))

    for path in files:
        df = pd.read_csv(path)
        df = df.rename(columns={"account": "account_id"})
       
        df = df[["account_id","queue", "status", "month", "day"]]
        df = df.dropna(subset=["account_id","queue", "status", "month", "day"])

        df.to_sql("monthly_status", conn, if_exists= "append", index = False)
        print(f"{len(df)} rows inserted into monthly_status table")

def main():
    conn = connect_to_db()
    try:
        load_accounts(conn)
        load_daily_status(conn)
        load_monthly_status(conn)
        conn.commit()
    finally:
        conn.close()
    print("Data load complete")


if __name__ == "__main__":
    main()
