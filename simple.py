'''
all primitive types are immutable in python. means you can not change value in place
mutables - list,set,dict
'''
num1=10
num2=10
print(id(num1))
print(id(num2))
num2=20
print("Address of num2 - 20: ",id(num2))
num3=20.0
print("Address of num3 - 20.0 : ",id(num3))
print(num2==num3)#True
print(num2 is num3)#False

