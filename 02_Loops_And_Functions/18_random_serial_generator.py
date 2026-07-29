"""
File: random_serial_generator.py
Author: Ibrahim Zakaria
Learning Outcomes (LOs):
- Import and utilize Python built-in modules ('string' and 'random') for data generation.
- Access and concatenate built-in string constants (ascii_letters, digits).
- Control program flow using a 'while' loop with a decrementing condition counter.
- Generate random integers and use them as list indices to extract random characters.
- Accumulate data dynamically into a List using the 'append()' method.
- Convert a List of characters into a single cohesive String using the 'join()' method.
- Encapsulate reusable logic within a custom function that returns a value instead of printing it.
"""

import string 
import random

def make_serial(count):
    """Generates a random alphanumeric serial number of a specified length."""
    
    # 1. The Ingredients: Create a string of all possible characters (A-Z, a-z, 0-9)
    all_char = string.ascii_letters + string.digits
    char_count = len(all_char)
    
    # 2. The Container: Create an empty list to store the randomly selected characters
    serial_list = []    

    # 3. The Loop: Keep picking characters until the required 'count' reaches 0
    while count > 0:
        # Pick a random index between 0 and the last index of our characters string
        random_number = random.randint(0, char_count - 1)
        
        # Get the character at that specific random index
        random_char = all_char[random_number]
        
        # Add the selected character to our container
        serial_list.append(random_char)
        
        # Decrease the counter by 1 to avoid an infinite loop
        count -= 1
        
    # 4. Assembly: Join all the characters in the list into a single string with no spaces
    return "".join(serial_list)

# Test the function by generating and printing a 10-character serial
print(make_serial(10))