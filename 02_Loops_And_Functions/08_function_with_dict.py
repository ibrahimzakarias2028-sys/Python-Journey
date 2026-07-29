#Apllication On Using Function&Dict

main_skills = {
    "jss" : "50%",
    "css" : "40%",
    "html" : "30%"
}



def det(name,**skills):
    print(f"Hello {name}, your skills and progress:")
    for skill,value in skills.items():
        print(f"{skill} => {value}")
det("Ramy",**main_skills)