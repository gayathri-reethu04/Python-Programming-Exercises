import re
a=input("Enter Aadhaar Number : ")
x=r"\d{12}"
if (re.match(x,a)):
    print("Valid Aadhaar number")
else:
    print("Invalid Aadhar number")
