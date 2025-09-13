import connection

try:
    qry="select * from pymsql"
    connection.cur.execute(qry)
    print("all records are bellow")
    print('='*20)
    fdata=connection.cur.fetchall()
    for rec in fdata:
        print(rec)

except connection.mc.DatabaseError as db:
    print(db)