lst_city=['Ahemdabad','Baroda','Surat','Diu']
c_name=input("enter city ")
for i in lst_city:
    if i==c_name:
        print(f"{c_name} is available")
        break
else:
    print(f"{c_name} is not available")
       
