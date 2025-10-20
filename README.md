# Intro_to_DB

This project contains files for the "Discovering Databases" / Intro to DB tasks.

Files:
- alx_book_store.sql  - Database + schema (creates DB and tables)
- MySQLServer.py      - Python script to create the database
- task_2.sql          - SQL to create tables inside alx_book_store
- task_3.sql          - SQL to list tables (uses INFORMATION_SCHEMA)
- task_4.sql          - SQL to show full description of BOOKS table
- task_5.sql          - SQL to insert a single customer row

Usage:
1. Edit MySQLServer.py to set your MySQL user/password if necessary.
2. Run: `python3 MySQLServer.py` to create the database.
3. Use the mysql client to execute SQL files, e.g.:
   - `mysql -u root -p < alx_book_store.sql`
   - `mysql -u root -p alx_book_store < task_2.sql`
   - `mysql -u root -p alx_book_store < task_3.sql`
   - `mysql -u root -p alx_book_store < task_4.sql`
   - `mysql -u root -p alx_book_store < task_5.sql`
