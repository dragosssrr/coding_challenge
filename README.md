**--TASK SUMMARY--**



**Task 1** - Database design \& loading the data

* Created three normalized tables: accounts, daily_status, monthly_status
* Applied 3rd NF: no redundancy, clear primary key - foreign key relationships.
* Loaded data from 2025-01-01 onwards using pandas.
* Renamed account -> account_id
* Dropped rows with missing fields
* Enforced foreign keys with PRAGMA foreign_keys = ON in order to guarantee that all relationships remain consistent as data is loaded.



**Task 2** - Accounts with activity on or after 2025-01-01

* Identified accounts with any queue/status change on or after 2025-01-01
* Used a UNION of daily and monthly status sources
* Added account details from accounts
* Exported results as accounts_with_activity_2025.csv



**Task 3 & Task 4** - Latest State as of 27th Nov where queue like in ('collections', 'legal')

* Combined daily and monthly changes into a unified timeline
* Converted monthly snapshots into datetime string for correct comparison
* Selected the latest change per account on or before 2025-11-27 23:59:59
* Filtered accounts in queues: collections or legal
* Joined with accounts to include name and address.
* Stored results in a materialized table and exported into csv file "latest_status"



**Task 5** - Performance Measurement

* Applied light SQLite tuning using PRAGMA statements and ANALYZE
* Executes the query multiple times using time.perf_counter()
* Computes an average runtime in order to create a comparison between no indexes and no indexes versions



**INDEXES** were made in order to improve thequery runtime, added them on the columns directly involved in filtering (queue and change_datetime) and JOIN (accounts)

**SQLite PRAGMA settings** applied for safe performance

jurnal_mode = WAL - improves concurrent reads and reduces I/O delay

synchronous = NORMAL - lowers fsync overhead while staying safe

temp_store = MEMORY - stores temporary data in RAM

cache_size = -20000 - increases page cache (~20MB)

ANALYZE - helps the optimizer choose the best query plan



**PERFORMANCE MEASUREMENT RESULTS**

Execution time without indexes: 0.001267

Execution time with indexes: 	0.001114

Speedup: ~1.14x

