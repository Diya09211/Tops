def data_insert :
try :
    name = input("enter u r name")
    address = input("enter u r address")
    city = input("enter u r city")
    sql = "insert into customer(name,address,city) values (%s,%s,%s)"
    x=(name,address,city)
    cursor,execute(sql,x)
    mydb.commit()
    except mysql.connector.Error as Err
    print("data not inserted" + err)
    
    


