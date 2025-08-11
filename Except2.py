#Exception Handling
try:
    L=[1,2,3]
    print(10/0)
    L[6]=0
except ZeroDivisionError:
    print("Can't divide by zero")
    #read again from user & repeat
except IndexError:#we existing exceptions name
    print("Index Error Occured")
finally:
    print("this happens no matter what")
    
    
