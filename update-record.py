import connection

try:
    qry="update pymsql set ver=%d where pyid=%d"
    connection.cur.execute(qry %(1,2))
    print("record updated")
    connection.con.commit()
except connection.mc.DatabaseError as db:
    print(db)