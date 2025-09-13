
from operation import  Addrecord,Delrecord,updaterecord,searchrecord,viewrecord
import dbcon
print("Enter bellow perform operation:")
print('-'*20)
print("1)Add Emp record")
print('2)delete emp record')
print('3)update Emp Record ')
print('4)view records')
print('5)search Emp Record')
print('6)exit')
print('-'*20)
num=int(input("option:"))

try:
   while(True):

        match (num):
            case 1:
                Addrecord()
            case 2:
                Delrecord()
            case 3:
                updaterecord()
            case 4:
                viewrecord()
            case 5:
                searchrecord()
            case 6:
                print("thank you for use")

            case _:
                print("invalid input")

except  dbcon.mc.DatabaseError as db:
    print(db)
except ValueError:
    print("Enter value Error")
except TypeError:
    print("Enter valid ")



