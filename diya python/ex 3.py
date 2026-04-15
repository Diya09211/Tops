print("-----------KALYANI JWELLERS------------------")
name =  input("enter name : ")
age = int(input("enter age : "))
gender = input("enter gender : ")
product = input("enter product name : ")
product_gram = int(input("enter a product_gram : "))

current_goldprice = 5752
making_charges = 845

print("-------------------------------------------------")

total_goldprice = current_goldprice * product_gram
print(f"total gold price : {total_goldprice}") 

print("--------------------------------------------------------")
total_making = making_charges * product_gram
print(f"total making charges : {total_making} ")

print("----------------------------------------------------------")
gross_amount = total_goldprice + total_making 
print(f"gross amount :{gross_amount} = {total_goldprice + total_making}")
purchase = gross_amount


if gender == 'M' :
  if age > 65 :
    if purchase >= 21000 and purchase < 31000 :                                          
      print("discount is 20%")
      discount = total_goldprice * 20/100
      final = purchase - discount
      print(f"final price to pay : {final}")
    elif purchase >= 31000 and purchase <51000 : 
      print("discount is 30%")
      discount = total_goldprice * 30/100
      final = purchase - discount
      print(f"final price to pay : {final}")
    else  :
      print("discount is 35%")
      discount = total_goldprice * 35/100
      final = purchase - discount
      print(f"final price to pay : {final}") 
  else:
    if purchase >= 21000 and purchase < 31000 :
      print("discount is 10%")
      discount = total_goldprice * 10/100
      final = purchase - discount
      print(f"final price to pay : {final}")
    elif purchase >=31000 and purchase < 51000 :
      print("discount is 20%")
      discount = total_goldprice * 20/100
      final = purchase - discount
      print(f"final price to pay : {final}")
    else :
      print("discount is 25%")
      discount = total_goldprice * 25/100
      final = purchase - discount
      print(f"final price to pay : {final}")
elif gender == 'F' :
   if age > 65 :
     if  purchase >= 21000 and purchase < 31000 :
        print("discount is  25%")
        discount = total_goldprice * 25/100
        final = purchase - discount
        print(f"final price to pay : {final}")
     elif purchase >= 31000 and purchase < 51000 : 
      print("discount  is 30%")
      discount = total_goldprice * 35/100
      final = purchase - discount
      print(f"final price to pay : {final}")
     else  :
      print("discount is 40%")
      discount = total_goldprice * 40/100
      final = purchase - discount
      print(f"final price to pay : {final}") 
   else :
     if purchase >= 21000 and purchase < 31000 :
      print("discount is 15%")
      discount = total_goldprice * 15/100
      final = purchase - discount
      print(f"final price to pay : {final}")
     elif purchase >=31000 and purchase < 51000 :
      print("discount is 25%")
      discount = total_goldprice * 25/100
      final = purchase - discount
      print(f"final price to pay : {final}")
     else :
      print("discount is 30%") 
      discount = total_goldprice * 30/100
      final = purchase - discount
      print(f"final price to pay : {final}")
else :
  print("invalid gender")      
    
  
print("----------------------------------------------------------------")
total_net_amount = gross_amount - discount
print(f"total net amount : {total_net_amount}")





