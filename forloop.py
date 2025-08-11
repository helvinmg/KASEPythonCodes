s="abcdefghi"
ns =""
for i in s:
    ns = i + ns
print(ns)

rev=""
'''range(8,-1,-1) ->8,7,6,5,4,3,2,1,0 '''
for i in range(len(s)-1,-1,-1):
    rev=rev+s[i]
print(rev)

#print alternative characters
