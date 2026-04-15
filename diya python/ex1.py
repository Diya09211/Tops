#import mysql
import mysql.connector
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="tops"
        )
cursor = mydb.cursor()
print("db connected")

def data_insert():
    try:
        name = input("Enter your name: ")
        address = input("Enter your address: ")
        city = input("Enter your city: ")

        sql = "INSERT INTO customer (name, address, city) VALUES (%s, %s, %s)"
        x = (name, address, city)

        cursor.execute(sql, x)
        mydb.commit()

        print("Data inserted successfully")

    except mysql.connector.Error as err:
        print("Data not inserted:", err)

# update tablename set colum  where id = ?//3 - 3 xyz js //2 record update
#enter u id = 2 =
#selct * from table where id = ? // edit profile - text
#switch v if else is
def data_update():
    try:
        id = input("enter u r id")
        name = input("Enter your name: ")
        address = input("Enter your address: ")
        city = input("Enter your city: ")
        
        sql = "update customer set name=%s , email=%s, age=%s where id=%s"
        val=(id,name,address,city)

        cursor.execute(sql,val)

        mydb.commit()
    except mysql.connector.Error as err:
        print("Data not updated:", err)
    
#input delete from tab where id=?
def data_deleted():
    try:
        id = input("enter u r id")    
        sql = "delete from customer where id=%s"
        val=(id,)

        cursor.execute(sql,val)

        mydb.commit()

    except mysql.connector.Error as err:
        print("Data not deleted:", err)

def data_fetch():
    try:
        cursor.execute("select * from customer")  
        data = cursor.fetchall()
        for i in data:
         print(i)
    except mysql.connector.Error as err:
        print("Data not fetch :", err)  

while True:
    print("1. Insert Data")
    print("2. Update Data")
    print("3. Delete Data")
    print("4. Fetch Data")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        data_insert()
    elif choice == "2":
        data_update()
    elif choice == "3":
        data_delete()
    elif choice == "4":
        data_fetch()
    elif choice == "5":
        print("done")
        break
    else:
        print("wrong")









