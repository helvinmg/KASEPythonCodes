mon_salary=int(input("Enter the monthly salary: "))
ann_salary=mon_salary*12
if ann_salary<=500000:
    print("No Tax Applicable")
    print("In hand salary: ",mon_salary)
elif ann_salary>500000 and ann_salary<=700000:
    tax=5/100*ann_salary
    print("Yearly Tax Applicable: ",tax)
    inhand_sal=(ann_salary-tax)/12
    print("In hand salary: ",inhand_sal)
elif ann_salary>700000 and ann_salary<=1000000:
    tax=10/100*ann_salary
    print("Yearly Tax Applicable: ",tax)
    inhand_sal=(ann_salary-tax)/12
    print("In hand salary: ",inhand_sal)
.........
else:
    tax=30/100*ann_salary
    print("Yearly Tax Applicable: ",tax)
    inhand_sal=(ann_salary-tax)/12
    print("In hand salary: ",inhand_sal)
