for i in range(10,100,10):
    if i>50:
        print(i)
else:
    print("hi")

for i in range(10,100,10):
    print(i)
    if i==50:
        break
else:
    print("hi")
