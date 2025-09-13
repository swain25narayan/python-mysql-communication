import  connection

try:
     qry=("insert into pymsql values(1,'python 0.1',0,1991),(2,'python 1',2,1992),"
     "(3,'python 2',2,1999),(4,'python 3.0',3,2003)")
     connection.cur.execute(qry)
     connection.con.commit()
     print("record  created!")

except connection.mc.DatabaseError as dbError:
     print(dbError)