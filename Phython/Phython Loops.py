#loops are basically repeat block of code multiple times without writing again and again
#Types of loops
# 1. for---It will check count of range and index based on that it will execute that many times 
# 2. while---It will repeats block of code as long as a condition is true and comes out if condition is false


for a in range(0,11):
    if a == 2:
        print("true")
    elif a == 3:   
        print ("wait")
            
    else:
        print("loss")
        continue


password = "s"
password = str(input("enter the pass:"))

while password =="sundeep":
    password = str(input("enter the pass:"))

print ("Acess granted")







    