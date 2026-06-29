#File handling------It is used to store data permanentlt into a file 
# open()----it is used to open the file 
# w------It is used to write the data
# r-------It is used to write the data 
# a------It is used to append the data
# close()-----It is used to close the data

file = open("data.xlsx","w")
file.write("Hello\nSundeep\nramya\nharish")
file.close()
file = open("data.xlsx","r")
print(file.read())
file.close()