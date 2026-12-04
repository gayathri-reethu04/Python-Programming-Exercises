sno=int(input("Enter student no : "))
sname=input("Enter name : ")
tol=0
for i in range(1,6):
    x=int(input(f"Enter marks of subject-{i} : " ))
    tol+=x
avg=tol/5
print("Total of 5 subjects : ",tol)
print("Average of 5 subjects : ",avg)
    
