num=int(input("enter no "))
count=0
while num>0:
    digit = num%10
    if digit%2==0:
        count+=1
    num=num//10
print("total even digits =",count)        
