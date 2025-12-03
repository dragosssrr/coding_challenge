import pandas as pd
import sqlite3

DB_PATH = "data_base.db"


QUERY = """
        SELECT DISTINCT a.account_id,
                        a.name,
                        a.address
        FROM accounts  a
        JOIN ( 
            SELECT account_id FROM daily_status WHERE changed_datetime >= '2025-01-01 00:00:00'
            UNION
            SELECT account_id FROM monthly_status
            ) AS active
        ON a.account_id = active.account_id
        ORDER BY a.account_id;
"""

def main():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(QUERY, conn)
    conn.close()

    df.to_csv('accounts_with_activity_2025.csv', index = False)
    print("report created")

if __name__ == "__main__":
    main()