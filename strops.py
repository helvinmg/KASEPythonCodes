st1="abcedf"
st2="xyzpqr"
st1,st2=st2,st1
a,b=10,20
a=b=30
res=""
if len(st1)==len(st2):
    for index in range(0,len(st1)):
        res=res+st1[index]+st2[index]
    print(res)
else:
    print("can not perform the operation")
