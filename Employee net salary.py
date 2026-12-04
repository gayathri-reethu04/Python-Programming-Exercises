def deduction(a,b):
    sum_deduction=a+b
    print("Deduction : ",sum_deduction)
    return sum_deduction
    
def allowance(a,b,c):
    sum_allowance=a+b+c
    print("Allowance : ",sum_allowance)
    return sum_allowance
    
def grosssalary(a,b):
    sum_grosssalary=a+b
    print("Gross salary : ",sum_grosssalary)
    return sum_grosssalary
    
def netsal(a,b):
    sum_netsal=a-b
    print("Net salary : ",sum_netsal)
    
eno=int(input("Enter employee number : "))
basic=int(input("Enter basic salary : "))
da=int(input("Enter DA : "))
ta=int(input("Enter TA : "))
hra=int(input("Enter HRA : "))
pt=int(input("Enter PT : "))
loan=int(input("Enter Loan : "))
a=allowance(da,ta,hra)
b=deduction(pt,loan)
c=grosssalary(basic,a)
d=netsal(c,b)

