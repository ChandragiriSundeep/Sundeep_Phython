# Exception handling----Try,except,Finally
# Exception handling---It is used to handle run time errors without stopping the program

try:
    x=int(input("enter the age:"))
    print(x)
except:
      print("Age did not match")
else:
     y=str(input("enter the name:"))
     print(y)
finally:
       print("finsih")
       
