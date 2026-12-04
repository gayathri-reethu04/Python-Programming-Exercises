import re
password=input("Enter password : ")
x=r"[A-Za-z_]{8,}"
if(re.fullmatch(x,password)):
    print("Valid password")
else:
    print("Invalid password")
    
