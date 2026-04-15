lst_city=['baroda','rajkot','delhi','mumbai','delhi','ahemdabad','baroda','rajkot']
count=0
checked=[]
for i in lst_city:
   if i not in checked:
      print(i,"---->",lst_city.count(i))
      checked.append(i)
print() 



# lst_city=['Ahemdabad','Baroda','Surat','Diu']
# for i in range(len(lst_city)):
#     print(i,"----",lst_city[i])
  
    