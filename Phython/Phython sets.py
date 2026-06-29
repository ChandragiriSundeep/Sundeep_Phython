#sets operation---unordered, cannot do not allow the duplicates{}
#sets operation----add,remove,clear,discard,union,intersection,difference

myset= {10,20,30,40}
myset.add(60)
myset.remove(10)
myset.discard(60)
print(myset)

a={1,2}
b={3,4}

c= a.union(b)
c= a.intersection(b)
c= a.difference(b)
print(c)


