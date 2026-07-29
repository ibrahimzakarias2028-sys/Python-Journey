#Showing People Progress

people={
    "Maher":{
        "html":"60%",
        "css":"50%",
        "js":"40%"
    },
    "Ramy":{
        "html":"30%",
        "css":"90%",
        "js":"20%"
    },
    "Majed":{
        "html":"70%",
        "css":"50%",
        "js":"10%"
    }
}

for name in people:
    print("="*50)
    print(f"{name}'s progress is:")
    for skill in people[name]:
        print(f"- {skill.upper()} => {people[name][skill]}")


print("="*50)

# Another way(cleaner):

for name,skills in people.items():
    print("="*50)
    print(f"{name}'s progress is:")
    for skill,progress in skills.items():
        print(f"- {skill.upper()} => {progress}")
