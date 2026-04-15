def studentdetails(roll_no,detail,age):
    print(f"{roll_no} - {detail} - {age}")
# studentdetails(1,"divya",20) 
# studentdetails(2,"kashish",19)   
r=int(input("enter roll no "))
n=input("enter name ")
a=int(input("enter age "))
studentdetails(r,n,a)
