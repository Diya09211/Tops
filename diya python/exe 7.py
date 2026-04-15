num=int(input("enter num"))
count=0
num1=num
while num!=0:
    rem=num%10
    print("rem=== ",rem)
    count+=1
    num=num//10
    print("num=== ",num)
print(f"{num1} contains {count} digit")    