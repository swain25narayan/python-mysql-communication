import mysql.connector as mc

con=mc.connect(host="localhost",
               user="root",
               password="n123"
               ,database="mysqldb")
cur=con.cursor()
