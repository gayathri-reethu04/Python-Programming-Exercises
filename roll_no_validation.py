import re
rollno=input("Enter roll number : ")
x=r"^26[M,m,B,b]11[M,m,B,b][C,c]\d{3}$"
if(re.match(x,rollno)):
    print("valid roll number ")
else:
    print("invalid")
