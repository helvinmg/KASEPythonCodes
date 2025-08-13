#Writing into a file
try:
    fileob=open("contentnew.txt","w")
    fileob.write("hi hello")
    fileob.writelines(["test\n","pqr"])
except Exception:
    print("Some issue happened!")
finally:
    fileob.close()
