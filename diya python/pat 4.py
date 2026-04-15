num=int(input("enter no "))
for i in range(num):
    for j in range(num,i,-1):
        print(chr(65+j),end=" ")
    print()    