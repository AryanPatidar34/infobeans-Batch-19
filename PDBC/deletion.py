import mysql.connector



conn= mysql.connector.connect(
  host="localhost",
  port=3306,
  user="root",
  password="1234",
  database="batch19"
)

cursor=conn.cursor()


# -----------creation --------------
# cursor.execute("create table pdbc (id int primary key,name varchar(20))")
# conn.commit()
# cursor.close()
# conn.close()




# -----------insertion --------------
# cursor.execute("insert into pdbc (id,name) values (101,'Aman'),(102,'Ayan'),(103,'Gaman'),(104,'AWS')")
# conn.commit()


# fetch using loop
# cursor.execute("select * from pdbc")
# for row in cursor:
#     print(row)



# -------------deletion --------------

# id=int(input("Enter id "))
# cursor.execute("insert into pdbc (id,name) values (1,'Deepika'),(2,'shivam')")
# query=("delete from pdbc where id=%s")
# cursor.execute(query,(id,))


# cursor.execute("select * from pdbc")
# print(cursor.fetchall())
# cursor.close()
# conn.close()