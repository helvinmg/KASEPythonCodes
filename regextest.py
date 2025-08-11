#Read a mob number from user and display message if its a valid indian mob or not
#syntax - re.search("patten","string")
import re
#find all variable and functions inside a module -> print(dir(re))
mobno=input("Enter your mob number in 10 digits without +91: ")
#mobno="9539398553"
#patt=re.compile('^[6-9][0-9]{9}$')
res=re.match(r'^[6-9][0-9]{9}$',mobno)
if res!=None:
    print("You entered in correct format")
else:
    print("Please follow the correct format")

