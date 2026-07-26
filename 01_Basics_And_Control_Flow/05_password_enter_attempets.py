#Password Enter Attempts

password = "Osama@1"
attempts = 3
pass_enter = input ("Enter Your Password ")
while pass_enter != password:
    attempts -= 1 
    print(f"Password is wrong, { "last attempt!" if attempts == 0 else f"{attempts} attempts left" }")
    pass_enter = input ("Try Again. ")
    if attempts == 0 :
        print("You Can't Try Any More")
        break