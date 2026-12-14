import mysql.connector



conn= mysql.connector.connect(
  host="localhost",
  port=3306,
  user="root",
  password="1234",
  database="batch19"
)

cursor=conn.cursor()
id=int(input("Enter id"))
query=("select * from pdbc where id=%s")
cursor.execute(query,(id,))
# print(cursor.fetchall())      or 
for row in cursor:
    print(row)
conn.close()
cursor.close()