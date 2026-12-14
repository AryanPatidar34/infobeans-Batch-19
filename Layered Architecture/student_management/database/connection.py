import mysql.connector
class Database:
    def connect(self):
        connection=mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="batch19",
            autocommit=True,)
        if connection.is_connected:
            print("connected")
            return connection


# d=Database()
# d.connect()
