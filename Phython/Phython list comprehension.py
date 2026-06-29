#list comprehension is a short form to create a list 
#It uses one line code instaed of loop
# it is simple and looks simple code
# we can also condition inside it 

#numbers=[]

#for i in range(1,9):
#   if i % 2== 0:
#       numbers.append(i)
#print(numbers)

numbers=[i for i in range(1,9) if i %2!=0]
print(numbers)