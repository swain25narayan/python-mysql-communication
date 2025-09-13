import  dbcon
def Addrecord():
    while(True):
        eid=int(input("enter your id:"))
        name=input("Enter name:")
        salary=float(input("Eter salary:"))
        qry="insert into emp values(%d,'%s',%f)"
        dbcon.cur.execute(qry %(eid,name,salary))
        dbcon.con.commit()
        print("record saved...")
        print("dont wanto add record pressd @:")
        addrec=input()
        if addrec=='@':
            break

def Delrecord():
        eid=int(input("enter your id:"))
        qry="delete from emp where id =%d"
        dbcon.cur.execute(qry %(eid))
        dbcon.con.commit()
        print("record Deleted...")


def updaterecord():
    eid = int(input("enter your id:"))
    name = input("Enter name:")
    salary = float(input("Eter salary:"))
    qry = "update emp set id=%d,name='%s',salary=%f where id=%d "
    dbcon.cur.execute(qry % (eid, name, salary,eid))
    dbcon.con.commit()
    print("record updated...")


def viewrecord():
    qry = "select * from  emp"
    dbcon.cur.execute(qry)
    data=dbcon.cur.fetchall()
    if data==None:
        print("no record present")
    else:
        print("all records")
        print("-" * 20)
        for rec in data:
            print(rec)



def searchrecord():
    name = input("Enter name:").lower()
    qry = "select * from emp where name='%s'"
    dbcon.cur.execute(qry %(name))
    data=dbcon.cur.fetchall()
    if data==None:
        print("not record found")
    else:
        print("employee record details")
        print('-' * 20)
        for rec in data:
            print(rec)



