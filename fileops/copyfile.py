#copy file
try:
    readob=open("input.txt","r")
    data=readob.read()
    readob.close()
    wrob=open("output.txt","w")
    wrob.write(data)
    wrob.close()
except Exception:
    print("Operation unsuccessful")
else:
    print("Operation Successful")
