# Sting operation helps to change, search, find
# string types: 1. upper
#               2.lower
#               3.strip
#               4.replace
#               5.count
#               6.find
#               7.split

text = input("enter name:").upper()
print(text)

text = input("enter name:").lower()
print(text)

text = input("enter name:").strip()
print(text)

text="Sundeep is bad"
print(text.replace("is","has"))
print(text.count("e"))
print(text.find("a"))
print(text.split())
