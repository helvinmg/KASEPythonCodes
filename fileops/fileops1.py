#File Handling
fileob=open("content.txt","r")
'''
data1=fileob.read(20)
data2=fileob.read(10)
print(data1)
print(data2)'''
'''fline=fileob.readline()
print(fline)
sline=fileob.readline()
print(sline)'''
all_lines=fileob.readlines()
print(all_lines)
