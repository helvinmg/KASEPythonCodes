#append
try:
    fileob=open("abc.txt","a+")
    fileob.write("test")
    fileob.seek(0)
    print(fileob.read())
except Exception:
    print("Operation unsuccessful")
else:
    print("Operation Successful")
