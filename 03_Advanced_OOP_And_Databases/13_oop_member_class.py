"""
File: oop_member_class.py
Author: Ibrahim Zakaria Hassam
Learning Outcomes (LOs):
- Understand and implement Object-Oriented Programming (OOP) fundamentals.
- Create a Python Class and initialize attributes using the __init__ constructor.
- Define instance methods and access class attributes using 'self'.
- Apply DRY (Don't Repeat Yourself) principle by calling methods within other methods.
- Control script execution and module imports using the Main Execution Guard (if __name__ == '__main__':).
"""

class Member:
    def __init__(self, first_name, second_name, last_name, gender):
    
        self.fname = first_name

        self.sname = second_name
        
        self.lname = last_name
        
        self.gender = gender

    
    def full_name(self):
        return f"{self.fname} {self.sname} {self.lname}"

    def name_with_title(self):
        if self.gender == "Male":
            return f"Welcome Mr {self.fname}"
        elif self.gender == "Female":
            return f"Welcome Miss {self.fname}"

    def get_all_info(self):
        return f"{self.name_with_title()}, Your full name is {self.full_name()}"
    
#----------------------------------------------------------------------------------------------------------------
#Testing:

if __name__ == "__main__":
    Member_one = Member("Ahmed", "Maher", "Salah", "Male")
    Member_two = Member("Ramy", "Mazen", "Elzero", "Male")
    Member_three = Member("Mona", "Mohamed", "Ali", "Female")

    print(Member_one.full_name())
    print(Member_two.full_name())
    print(Member_three.full_name())
    print("-" * 50)
    print(Member_one.name_with_title())
    print(Member_two.name_with_title())
    print(Member_three.name_with_title())
    print("-" * 50)
    print(Member_one.get_all_info())
    print(Member_two.get_all_info())
    print(Member_three.get_all_info())