#Exception Handling
try:
    L=[1,2,3]
    L[10]=0
except Exception:
    print("Error Occured")
else:
    print("Be happy no error")
finally:
    print("Error or not, I need salary")


    
    
