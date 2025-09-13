import  connection as c
qry="create table pymsql(pyid int,name varchar(15),ver int(8),rel_year varchar(10))"
c.cur.execute(qry)
print("relation created!")    \\