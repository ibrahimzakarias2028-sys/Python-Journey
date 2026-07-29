"""
File: sqlite_intro.py
Author: Ibrahim Zakaria
Learning Outcomes (LOs):
- Establish a connection to an SQLite database using Python's 'sqlite3' module.
- Create database tables programmatically using SQL commands (CREATE TABLE IF NOT EXISTS).
- Utilize a database cursor to execute queries and manage database operations.
- Iterate over Python data structures (lists) using 'enumerate()' to dynamically insert records.
- Secure data insertion by using parameterized queries (?) instead of f-strings to prevent SQL Injection.
- Understand the critical workflow of saving transactions (commit) and closing connections safely.
"""

import sqlite3

# 1. Establish connection and create cursor
db = sqlite3.connect("fapp.db")
cr = db.cursor()

# 2. Create table if it doesn't exist
cr.execute("CREATE TABLE if not exists users (user_id INTEGER, name TEXT)")

# 3. Data to be inserted
my_list = ["Ahmed", "Sayed", "Ibrahim", "Maher", "Mazen", "Ramy"]

# 4. Loop through the list and insert data
for key, user in enumerate(my_list):
    
    # Note: Avoided f-strings here and used (?) to prevent SQL injection.
    # First attempt: 
    # cr.execute(f"insert into users(user_id, name) values({key + 1}, '{user}')")
    cr.execute("insert into users(user_id, name) values(?, ?)", (key + 1, user))

# 5. Save changes and close connection
db.commit()
db.close()

print("Database created and data inserted successfully!")