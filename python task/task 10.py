num=int(input("enter no : "))
if num%2==0:
    for i in range(1,11):
        ans=num*i
        print(f'{num}*{i}={ans}')
else:
    print("Multiplication not perform")    