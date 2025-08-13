#append
try:
    fileob=open("abc.txt","a")
    fileob.write("test")#add to the EOF
except Exception:
    print("Operation unsuccessful")
else:
    print("Operation Successful")
