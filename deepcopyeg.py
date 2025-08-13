import copy as c
L3=[10,[1,2,3],30]
L4=c.deepcopy(L3)#deep copy
L3[0]=100#this is not reflected on L4
print("L3=",L3)
print("L4=",L4)
L3[1][0]=100#this is also not reflected on L4
print("L3=",L3)
print("L4=",L4)
