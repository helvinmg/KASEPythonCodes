#default value for functions
def add(n1=0,n2=0,n3=0):
    return n1+n2+n3

def greet(user,time=10):
    if time in range(1,12):
        return f"Good morning {user}"
    else:
         return f"Good afternoon {user}"
