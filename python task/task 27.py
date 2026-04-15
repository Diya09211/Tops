num=int(input("enter no"))
for i in range(num,0,-1):
    for j in range(i):
        print(" * ",end=" ")
    print()      
for i in range(2,num+1):
    for j in range(i):
        print(" * ",end=" ")
    print()