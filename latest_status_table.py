import pandas as pd
import sqlite3

DB_PATH = "data_base.db"


QUERY = """
       DROP TABLE IF EXISTS latest_status;
       
       CREATE TABLE latest_status AS
       WITH all_changes AS (
       SELECT account_id,
              queue,
              status,
              changed_datetime as change_dt     
        FROM daily_status

        UNION ALL

        SELECT account_id,
               queue,
               status,
               '2025-' || printf('%02d', month) || '-' || printf('%02d', day) || ' 00:00:00'
                AS change_dt
        FROM monthly_status   
        ),
        max_change AS (
        SELECT account_id,
               MAX(change_dt) as latest_change_dt
        FROM all_changes
        WHERE change_dt <= '2025-11-27 23:59:59'
        GROUP BY account_id
        ),
        latest AS (
        SELECT ac.account_id,
               ac.queue,
               ac.status,
               ac.change_dt AS latest_update_datetime
        FROM all_changes ac
        JOIN max_change mc
        ON ac.account_id = mc.account_id
        AND ac.change_dt = mc.latest_change_dt
        )
        SELECT a.account_id,
               a.name,
               a.address,
               l.latest_update_datetime,
               l.queue,
               l.status
        FROM latest l
        JOIN accounts a
        ON a.account_id = l.account_id
        WHERE l.queue IN ('COLLECTIONS', 'LEGAL')
        ORDER BY a.account_id;
"""

def main():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.executescript(QUERY)
    conn.commit()
    conn.close()

    

if __name__ == "__main__":
    main()