print("--------------------Shoppin List----------------------------------")

Shopping_List=['grocery','shoes','clothes','vagetables']
print(Shopping_List)
while True:
    print("\n1. Add item")
    print("\n2. Update")
    print("\n3. Delete")
    print("\n4. Search ")
    print("\n5. View List")
    print("\n6. Exit")
    
    choice=int(input("Enter choice "))
    match choice:
        case 1:
            Add_item=input("what do you wnt to add ")
            Shopping_List.append(Add_item)
            print(Shopping_List)
        
        case 2:
            update=input("Enter item you want to update ")
            if update in Shopping_List:
                new_item=input("Enter new item ")
    
                index=Shopping_List.index(update)
                Shopping_List[index]=new_item
                print(f"Updated  List {Shopping_List}")
            else:
                print(f"{update} item is not available in list" )
        
        case 3:
            Delete=input("what do you want to delete?  ")
            for i in Shopping_List:
                if i==Delete:
                    Shopping_List.remove(Delete)
                    break
            else:
                print(f"{Delete} is unavailable in list")
            print(Shopping_List)
        
        case 4:
            Search=input("which item you search ?  ")    
            for i in Shopping_List:
                if i==Search:
                    print(f"{Search} is available in list")
                    break
            else:
                print(f"{Search} is unavailable in list")
        
        case 5:
            print(Shopping_List)

        case 6:
            print("program is end.")
            break               
        