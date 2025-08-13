#read and write
try:
    fileob=open("abc.txt","r+")#read write
    print(fileob.read())
    fileob.write("test")
    fileob.seek(0)
    print(fileob.read())
except Exception:
    print("Operation unsuccessful")
else:
    print("Operation Successful")
