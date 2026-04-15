age = int(input("enter age "))
if age<=2 and age>=0:
    print("infant ")
elif age<=18 and age>=3:
    print("minor ")
elif age<=50 and age>=19:
    print("adult") 
elif age<=70 and age>=51:
    print("seniur")
elif age<=105 and age>=71:
    print("super senior") 
else:
    print("invalid age")      