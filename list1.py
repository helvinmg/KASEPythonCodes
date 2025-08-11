#list bulit-in function
EL1=[]
EL2=list()
L=[2,4,6,8,10]
print(EL1,EL2,L,sep="\n")
#access and update using index
print(L[0])
L[0]=20
print(L)
#adding single element
L.append(12)
print(L)
#adding multiple values
L.extend([14,16,18])
print(L)
#adding in bw
L.insert(4,25)
print(L)
del L[0]
print(L)
L.pop(0)#remove 0th ind element
print(L)
L.pop()#remove last element
L[-1]=12
print(L)
L.remove(12)#remove 12
print(L)

