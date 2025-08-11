#set
#unordered, there is no index, it can not have duplicate value
myset={1,2,3,3,4,5,6,6,1}
print(myset,type(myset))
L=[1,1,1,1,3,3,3,87,12,10]
print(list(set(L)))
#adding elements
myset.add(10)
myset.add(66)
print(myset)
myset.update({51,61})
print(myset)
#removing random element
myset.pop()
print(myset)


