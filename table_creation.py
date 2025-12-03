import sqlite3

DB_PATH = "data_base.db"

def data_base():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    
    cur.executescript(
        """
        DROP TABLE IF EXISTS accounts;
        DROP TABLE IF EXISTS daily_status;
        DROP TABLE IF EXISTS monthly_status;
        CREATE TABLE accounts(
        account_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT
        );
        CREATE TABLE daily_status(
        id INTEGER PRIMARY KEY,
        account_id INTEGER NOT NULL,
        queue TEXT NOT NULL,
        status TEXT NOT NULL,
        changed_datetime TEXT NOT NULL,
        FOREIGN KEY(account_id) REFERENCES accounts(account_id)
        );
        CREATE INDEX dailystatus_account ON daily_status(account_id);
        CREATE INDEX dailystatus_queue ON daily_status(queue);
        CREATE INDEX dailystatus_changed ON daily_status(changed_datetime);
        CREATE TABLE monthly_status(
        id INTEGER PRIMARY KEY,
        account_id INTEGER NOT NULL,
        queue TEXT NOT NULL,
        status TEXT NOT NULL,
        month INTEGER NOT NULL,
        day INTEGER NOT NULL,
        FOREIGN KEY (account_id) REFERENCES accounts(account_id)
        );
"""
    )
    conn.commit()
    conn.close()

    print("Database created:", DB_PATH)


if __name__ == "__main__" :
    data_base()   