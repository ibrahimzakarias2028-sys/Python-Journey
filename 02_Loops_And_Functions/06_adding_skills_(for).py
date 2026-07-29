#Adding Skills

skills = {
    "python" : "%90",
    "css" : "%60",
    "jss" : "%30"
}
for skill in skills:
    print(f"My progress in {(skill)} is: {skills[skill]}")
else:
    add = input("Write a new skill ")
    prog = input("Write Your progress in it: ").strip()
    if not prog.endswith("%"):
        prog = f"%{prog}"  
        
    skills[add] = prog
    
    print("# skill added!")

    for skill in skills:
        print(f"My progress in {skill} is: {skills[skill]}")