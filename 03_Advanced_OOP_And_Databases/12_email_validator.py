# email_validator

import re 
user_email = input("Please,enter Your E-mail: ")
search = re.findall(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",user_email)
empty_list = []
if search != [] :
    empty_list.append(user_email)
    print("Valid E-mial,Your E-mail has added!")
else:
    print("Invalid E-mail,try again")    

for email in empty_list:
    print(email)