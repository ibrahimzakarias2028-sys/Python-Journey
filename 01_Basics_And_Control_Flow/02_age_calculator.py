# Simple Age Calculator
print("#"*120)
print(" Welcome to \"Age Calc\",You can write the first letter of the calc unit or the full word. ".center(120,"#"))
print("#"*120)
age=int(input("Please Write Your Age Here. ").strip())
unit=input("Please Choose the Unit [Months,Weeks,Days,Hours]").lower().strip()
months=age*12
weeks=age*52
days=age*365
hours=days*24
if unit=="months" or unit=="m":
    print(f"You Chose \"Months\" Unit\nYou lived for {months} Months. ")
elif unit=="days" or unit=="d":
   print(f"You Chose \"Days\" Unit\nYou lived for {days} Days. ")
elif unit=="weeks" or unit=="w":
   print(f"You Chose \"Weeks\" Unit\nYou lived for {weeks} Weeks. ")
elif unit=="hours" or unit=="h":
    print(f"You Chose \"Hours\" Unit\nYou lived for {hours} Hours. ")
else:
    print("Please write one of the choices")