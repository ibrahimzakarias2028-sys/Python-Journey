"""
File: skills_tracker.py
Author: Ibrahim Zakaria
Learning Outcomes (LOs):
- Implement full CRUD operations (Create, Read, Update, Delete) using Python and SQLite.
- Build an interactive Command Line Interface (CLI) to accept and process user inputs.
- Secure SQL queries against Injection attacks by using parameterized execution with Tuples.
- Extract and format data fetched from the database using fetchall() and list indices.
- Manage database lifecycle properly by safely committing changes and closing connections.
"""

import sqlite3

# 1. Establish database connection and create cursor
db = sqlite3.connect("reapp.db")
cr = db.cursor()

# 2. Create the Skills table if it does not exist
cr.execute("CREATE TABLE if not exists Skills (User_id INTEGER, Skill TEXT, Progress INTEGER)")

# 3. Define a helper function to commit changes and close the database connection
def co_and_cl():
    db.commit()
    db.close()
    print("Connection To Database Is Closed.")

# Hardcoded User ID for the current session
uid = 1

# 4. Display menu and get user choice
input_message = """
What Do You Want To Do ?
"s" => Show All Skills
"a" => Add New Skill
"d" => Delete A Skill
"u" => Update Skill Progress
"q" => Quit The App
Choose An Option: 
"""
user_input = input(input_message).lower().strip()

# Valid commands list
command_list = ["s", "a", "d", "u", "q"]

# 5. Define core functions for each operation (Read, Create, Delete, Update)

def show_skills():
    """Fetches and displays all skills for the current user."""
    # Used (uid,) to pass as a proper Tuple
    cr.execute("SELECT * FROM Skills WHERE User_id =?", (uid,))
    results = cr.fetchall()
    
    print(f"You Have {len(results)} Skills.") 
    if results:
        print("Showing Skills With Progress: ")
        for row in results:
            # row[1] is Skill Name, row[2] is Progress
            print(f"Skill '{row[1]}' => Progress '{row[2]}%'")
    co_and_cl()

def add_skill():
    """Adds a new skill or prompts for an update if it already exists."""
    sk = input("Write New Skill Name: ").strip().capitalize()
    cr.execute("SELECT Skill FROM Skills WHERE Skill =? AND User_id =?", (sk, uid))
    results = cr.fetchone()
    
    if results:
        print("This Skill Has Already Been Added! You Can't Add It Again.")
        user_answer = input("Do You Want To Update It instead? (Yes/No): ").strip().capitalize()
        if user_answer == "Yes":
            prog = input("Enter New Skill Progress: ").strip()
            # Removed curly braces to pass arguments as a proper Tuple
            cr.execute("UPDATE Skills SET Progress =? WHERE Skill =? AND User_id =?", (prog, sk, uid))
            print(f"Skill '{sk}' Is Updated!")
    else:    
        prog = input("Enter Skill Progress: ").strip()
        cr.execute("INSERT INTO Skills(User_id, Skill, Progress) VALUES(?, ?, ?)", (uid, sk, prog))
        print(f"Skill '{sk}' Added!")
        
    co_and_cl() # Called once at the end to avoid "closed database" errors

def delete_skill():
    """Deletes a specific skill for the current user."""
    sk = input("Write Skill Name To Delete: ").strip().capitalize()
    cr.execute("DELETE FROM Skills WHERE Skill =? AND User_id =?", (sk, uid))
    print(f"Skill '{sk}' Is Deleted!")
    co_and_cl()

def update_skill():
    """Updates the progress of an existing skill."""
    sk = input("Write Skill Name To Update: ").strip().capitalize()
    prog = input("Enter New Skill Progress: ").strip()
    # Removed curly braces to pass arguments as a proper Tuple
    cr.execute("UPDATE Skills SET Progress =? WHERE Skill =? AND User_id =?", (prog, sk, uid))
    print(f"Skill '{sk}' Is Updated!")
    co_and_cl()

# 6. Command routing logic
if user_input in command_list:
    if user_input == "s":
        show_skills()
    elif user_input == "a":
        add_skill()
    elif user_input == "d":
        delete_skill()
    elif user_input == "u":
        update_skill()
    else: # If user input is "q"
        print("Quitting The App...")
        co_and_cl()
else:
    print(f"Sorry, Command '{user_input}' Is Not Found.")
    co_and_cl() # Ensures DB closes safely even if the command is invalid