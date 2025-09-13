import connection

try:
    qry="delete from pymsql  where pyid=4"
    connection.cur.execute(qry )
    print("record removed!")
    connection.con.commit()
except connection.mc.DatabaseError as db:
    print(db)