num=int(input("enter num"))
sum=0
count=0
num1=num
while num!=0:
    rem=num%10
    print("rem=== ",rem)
    count+=1
    sum=sum+rem
    print("sum of numbers is =",sum)
    num=num//10
    print("num=== ",num)
    if rem%2==0:
        even_digit=0
        print("even num")
        rem+=1
    else:
        print("odd num")
        odd_digit=0
        rem+=1        

print(f"{num1} contains {count} digit")    

