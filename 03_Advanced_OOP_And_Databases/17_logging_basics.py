"""
File: logging_basics.py
Author: Ibrahim Zakaria
Learning Outcomes (LOs):
- Implement the Python 'logging' module to track and record application events and errors.
- Configure logging settings including output file destination and append mode ('a').
- Customize the log message structure using formatting attributes (Time, Logger Name, Level, Message).
- Format date and time output using 'datefmt' directives (Day, Month, Year, Hours, Minutes, Seconds).
- Generate log entries with specific severity levels (e.g., CRITICAL, WARNING).
"""

import logging

# 1. Configure the basic settings for the logging system
logging.basicConfig(
    filename="app_events.log",       # The file where logs will be saved
    filemode="a",                    # Append mode: adds new logs without overwriting the previous ones
    format="(%(asctime)s) => |%(name)s| %(levelname)s => %(message)s", # Structure of the log message
    datefmt="%d/%B/%Y, %H:%M:%S"     # Added time format (Hours:Minutes:Seconds)
)

# 2. Generate log messages with different severity levels to test the configuration
logging.critical("This is a Critical Message! The system encountered a severe error.")
logging.warning("This is a Warning Message! Just testing the append mode.")

print("Logs have been successfully recorded in 'app_events.log'.")