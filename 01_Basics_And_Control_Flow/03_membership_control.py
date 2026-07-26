#Membership Control

admins = ["Ahmed", "Majed", "Ramy", "Mazen"]
name = input("Please enter your name ").capitalize().strip()

if name in admins:
    print(f"Hello {name} You're already an admin. ")
    print(admins)
    
    answer = input("Do you want to Update or Delete your name? ").capitalize().strip()
    
    if answer == "Yes":
        dissision = input("Delete or Update? ").capitalize().strip()
        
        if dissision == "Update":
            new_name = input("Please enter a new name. ")
            print(f"You're name is {new_name} now")
            admins[admins.index(name)] = new_name
            print(admins)
            
        elif dissision == "Delete":
            admins.remove(name)
            print(admins)
            
    elif answer == "No":
        print("Ok, Thank you")    

else: 
    print("You're not admin. ")