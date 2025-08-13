'''try:
    fileob=open("content.txt","r")
    print(fileob.read())
except Exception:
    print("Some issue happened!")
finally:
    fileob.close()'''
try:
    with open("content.txt","r") as fileob:
        print(fileob.read())
except Exception:
    print("Some issue happened!")


