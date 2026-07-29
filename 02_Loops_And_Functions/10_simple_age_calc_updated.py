# Simple age calculator(Updated)

import datetime

user_input = input("Please Enter Your Birthday, like this format (1990,5,10): ")


year, month, day = map(int, user_input.split(','))
birth_date = datetime.datetime(year, month, day)


time_now = datetime.datetime.now()

age_diff = time_now - birth_date

print(f"You Lived For: {age_diff}")