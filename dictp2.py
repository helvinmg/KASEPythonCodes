'''
Read key and values form user individually and construct a dictionary from it'''
n=int(input("How many key-value pair you have ? "))
userDictionary=dict()
for _ in range(n):
    key=input("Enter the key: ")
    value=input("Enter the value: ")
    userDictionary[key]=value#creating new key-value pairs
print("Constructed dictionary is",userDictionary)
