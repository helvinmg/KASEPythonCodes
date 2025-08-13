#File Handling
fileob=open("content.txt","r")
data1=fileob.read(25)
print(data1)
print(fileob.tell())#get current pos of file pointer
fileob.seek(100)#to move the pointer
print(fileob.tell())
data2=fileob.read(20)
print(data2)
