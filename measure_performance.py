import sqlite3
import time


DB_PATH ="data_base.db"

QUERY="""
    SELECT 
        d.account_id,
        a.name,
        a.address,
        d.changed_datetime,
        d.queue,
        d.status
    FROM daily_status d
    JOIN accounts a
        ON a.account_id = d.account_id
    WHERE d.queue IN ('COLLECTIONS', 'LEGAL')
        AND d.changed_datetime >= '2025-01-01 00:00:00';
"""

def apply_pragmas(conn: sqlite3.Connection) -> None:
    cur = conn.cursor()
    cur.execute("PRAGMA journal_mode = WAL;")
    cur.execute("PRAGMA synchronous = NORMAL;")
    cur.execute("PRAGMA temp_store = MEMORY;")
    cur.execute("PRAGMA cache_size = -20000;")
    cur.execute("ANALYZE;")
    conn.commit()

def drop_indexes() -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("DROP INDEX IF EXISTS dailystatus_account;")
    cur.execute("DROP INDEX IF EXISTS dailystatus_queue;")
    cur.execute("DROP INDEX IF EXISTS dailystatus_changed;")
    conn.commit()
    conn.close()

def create_indexes() -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.executescript(""" 
        CREATE INDEX IF NOT EXISTS dailystatus_account
            ON daily_status(account_id);

        CREATE INDEX IF NOT EXISTS dailystatus_queue
            ON daily_status(queue);

        CREATE INDEX IF NOT EXISTS dailystatus_changed
            ON daily_status(changed_datetime);
""")

def measure_query_time(repeats: int =  5) -> float:
    conn = sqlite3.connect(DB_PATH)
    apply_pragmas(conn)
    cur = conn.cursor()

    cur.execute(QUERY).fetchall()

    start = time.perf_counter()
    for _ in range(repeats):
        cur.execute(QUERY).fetchall()
    end = time.perf_counter()

    conn.close()
    return(end - start) / repeats

def main():
    drop_indexes()
    baseline_time = measure_query_time(repeats=5)

    create_indexes()
    indexed_time = measure_query_time(repeats=5)

    print(f"Avg execution time without indexes:{baseline_time:.6f} seconds.")
    print(f"Avg execution time with indexes:{indexed_time:.6f} seconds.")
    if indexed_time > 0:
        speedup = baseline_time / indexed_time
        print(f"Speedup factor: ~{speedup:.2f}x")

if __name__ == "__main__":
    main()