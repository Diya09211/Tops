num1=int(input("enter no "))
count=0
sum=0
num=num1
while num!=0:
    count=count
    rem=num%10
    mul=rem**count
    sum+=mul
    num=num//10
if sum==num1:
    print("Armstrong number")
else:
    print("Not Armstrong number")
