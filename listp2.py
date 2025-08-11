userlist=eval(input("enter your list: "))
uniquelist=[]
for item in userlist:
    if item not in uniquelist:
        uniquelist.append(item)
print("unique list",uniquelist)

