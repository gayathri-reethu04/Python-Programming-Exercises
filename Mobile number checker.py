import re
mobile=input("Enter mobile number : ")
x=r"\d{10}"
if(re.match(x,mobile)):
    print("Valid mobile number ")
else:
    print("Invalid mobile number ")
