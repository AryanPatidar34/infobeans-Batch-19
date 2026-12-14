import mysql.connector



conn= mysql.connector.connect(
  host="localhost",
  port=3306,
  user="root",
  password="1234",
  database="batch19"
)

if conn.is_connected():
    print("connected database")




cursor=conn.cursor()
cursor.execute("create table pdbc(id int,name varchar(20))")
cursor.close()
conn.close()


