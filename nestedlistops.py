DecodedValues=[[24,25.5,89,4],[67,89,10,0],[91,34,23,11]]
#1.Create a list containing sum of sub lists
# [142.5,166,159]
#2.reverse each individual inner list and create a new list
#[[4,89,25.5,24],[0,10,89,67],[11,23,34,91]]
for sublist in DecodedValues:
    for item in sublist:
        print(item,end=" ")
    print()

sumlist=[]
for sublist in DecodedValues:
    sumlist.append(sum(sublist))
print(sumlist)
