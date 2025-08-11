#Normal Creation
L1=[]
for i in range(2,21,2):
    L1.append(i)
print(L1)
#List Comprehension
#syntax: expression for value in iterable if cond
L2=[x for x in range(2,21,2)]
print(L2)
'''
Using comprehension method
1.create a list of odd numbers from 100-50
2.create a list of cubes of numbers from 1-10
3. create a list with double of values from list
myL=[4,5,6]
4. Create a list with multiples of both 4&5 in 1-100
'''
myL=[4,5,6]
oddList=[x for x in range(100,50,-1) if x%2!=0]
print(oddList)
cubeList=[x**3 for x in range(1,11)]
print(cubeList)
doubList=[x*2 for x in myL]
print(doubList)
multList=[x for x in range(1,101) if x%4==0 and x%5==0]
print(multList)
