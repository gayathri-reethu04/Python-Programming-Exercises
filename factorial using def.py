def fac(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
n=int(input())
if(n==0):
    print(1)
elif(n<=0):
    print("Impossible")
else:
    print(fac(n))
