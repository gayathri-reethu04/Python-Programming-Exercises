import re
email=input("Enter email : ")
pattern=r"^[A-Za-z0-9._+-]+@[a-zA-Z0-9]+\.[a-zA-Z]{2,}$"
if(re.fullmatch(pattern,email)):
    print("Valid Email Id")
else:
    print("Invalid Email Id")
