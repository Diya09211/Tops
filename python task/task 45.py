def check_num(num):
   for i in range(2,num):
      if num % i == 0:
        print(f"{num} is not prime number")
        break
   else:
        print(f"{num} is prime number")
        
n=int(input("enter num "))
check_num(n)         


