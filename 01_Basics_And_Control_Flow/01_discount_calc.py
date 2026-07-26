# Course Price Calculator with Location and Student Discounts
name=input ("What's your name? ").strip().capitalize()
country=input("Where are you from? ").strip().upper()
is_student=input("Are you a student? ").strip().capitalize()
course=100
if country == "EGYPT" or  country == "KSA":
   if is_student=="Yes":
    print (f"Hello {name} because you are from {country} and you are a student, your course price is ${course-90} only.")
   else:
     print(f"Hello {name} because you are from {country}, your course price is ${course-80}.")
else:
   print(f"Hello {name} because you are from {country}, your course price is ${course-60}.")
   