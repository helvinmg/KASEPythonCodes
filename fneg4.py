#Dynamic Arguments/ Special Arguments
def test(*args):
    print(args)
'''
create a python function which accepts
any number of arguments and return
sum of squares of all arguments.
Display a message if no arguments received
'''
def sqSum(*nums):
    if len(nums)>0:
        sq=[x**2 for x in nums]
        return(sum(sq))
    else:
        return "pass at least 1 value"
