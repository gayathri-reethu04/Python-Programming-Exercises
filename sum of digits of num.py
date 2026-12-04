def sum(lst):
    if len(lst)==0:
        return 0
    else:
        return int(lst[0])+sum(lst[1:])
n=input("Enter number : ")
lst=list(n)
print(sum(lst))
