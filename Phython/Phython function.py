# Function operetion-----block of resuable code using def
# function types: 1.simple function
#                 2. parameter function 
#                 3. return function

def sandy():
    print("welcome")
sandy()
sandy()
sandy()
#------Simple fuction-------

def sandy(a,b):
    print(a+b)
sandy(10,20)
#--------Parameter Function-------

def sandy(a,b):
    return(a-b)
print(sandy(23,22))
print(sandy(22,22))

#----------Return function---------



# Other functions in phython: 1.default arguments
#                             2.keyword arguments
#                             3.Multiple return arguments
#                             4.list as arguments
#                             5.lambda function

def sandy(name= "Sundeep",age=60):
   print("hello",name,age)
sandy("rohit")

#---------Default argument--------

def sandy(name, age):
    print(name,age)
sandy(age=20,name="sundeep")

#----------keyword arguments--------

def sandy(a,b):
    return(a+b,a-b,a/b)
x=sandy(20,30)
print(x)

#------------multiple return arguments-------

list=[10,20,30]
def sandy(Numbers):
    print(sum(Numbers))
sandy(list)

#-------List as arguments------

square = lambda x: x-x
print(square(6))
#--------Lambda argument------

