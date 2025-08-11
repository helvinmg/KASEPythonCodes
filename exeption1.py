#Exception Handling
try:
    num1=10
    num2=0
    print(num1/num2)
except ZeroDivisionError:#we existing exceptions name
    print("Error Occured")
finally:
    print("this happens no matter what")
    
    
