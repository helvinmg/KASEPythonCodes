#rectangle pattern printing
ch=input("Enter the character: ")
'''i=0
while i<7:
    print(i*ch)
    i+=1'''
for i in range(1,7):
    if i==5:
            break
    for j in range(1,i+1):
        print(ch,end="")
    print()

print("outside loop")
