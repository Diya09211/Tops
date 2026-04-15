import mysql
import mysql.connector

   try:
    mydb= mysql.connector.connect(
        host="localhost",
        usrname="root",
        password="",
        dbname="tops"
    )

    cursor = mydb.cursor()
    print("db connected")

    except mysql.connector.Error as Err
    print("db not connected" + Err)

#data insert- ui -terminal // name add city  sql execute - sql - %s 

def data_insert
try:
        name = input("enter u r name")
        address = input("enter u r address")
        city = input("enter u r city")

     sql = "insert into customer(name,address,city) values (%s,%s,%s)"   

     x=(name,address,city)
     cursor,execute(sql,x)
     mydb.commit()

     except mysql.connector.Error as Err
     print("data not inserted" + err)
    