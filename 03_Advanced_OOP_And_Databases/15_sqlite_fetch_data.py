"""
File: sqlite_fetch_data.py
Author: Ibrahim Zakaria
Learning Outcomes (LOs):
- Encapsulate database operations within functions for cleaner architecture and reusability.
- Implement 'try-except-finally' blocks for robust database error handling.
- Retrieve and display database records using SQL 'SELECT' queries and the 'fetchall()' method.
- Iterate over query results to format and output data cleanly.
- Safely manage database connections by ensuring closure in the 'finally' block, preventing resource leaks.
"""

import sqlite3

def get_all_data():
    db = None  # Initialize db to None to avoid UnboundLocalError if connection fails
    
    try:
        # 1. Connect to the database and create a cursor
        db = sqlite3.connect("fapp.db")
        cr = db.cursor()
        
        # 2. Execute the query to fetch all data
        cr.execute("SELECT * from users")
        results = cr.fetchall()
        
        print("Connected to Database Successfully")
        print("-" * 35)
        print("Showing Data:")
        
        # 3. Loop through the results and print them
        for row in results:
            print(f"User ID => {row[0]}, Name => {row[1]}")
            
    except sqlite3.Error as er:
        # Catch and display any database-related errors
        print(f"Database Error Happened: {er}")       
        
    finally:
        # 4. Always ensure the connection is closed, even if an error occurs
        if db:
            db.close()
            print("-" * 35)
            print("Connection To Database is Closed")

# Main Execution Guard to control script execution
if __name__ == "__main__":
    get_all_data()