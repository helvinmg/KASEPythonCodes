names=["arun","amal","arjun","aromal","athira"]
searchname=input("Enter the name: ")
for name in names:
    if name==searchname:
        print("found user")
        break
else:
    print("user not found")
