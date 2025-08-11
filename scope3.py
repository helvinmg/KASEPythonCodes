def test():
    global num
    num=10
    print("num inside fn",num)

num=20
test()
print("num oustide fn",num)

