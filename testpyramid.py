ch="*"
n=4
'''
for i in range(1,n+1,2):
        for j in range(1,i+1):
            print(" "*
            print(ch,end="")
        print()
'''
for i in range(1,n+1):
    print(" "*(n-i),end="")#4-1,4-2,4-3
    print(ch*(i*2-1))
for i in range(n-1,0,-1):
    print(" "*(n-i),end="")
    print(ch*(i*2-1))
'''
1*2-1=1
2*2-1=3
3*2-1=5'''
