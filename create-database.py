import  connection
qry="create database mysqldb1"
connection.cur.execute(qry)
print("database created!")