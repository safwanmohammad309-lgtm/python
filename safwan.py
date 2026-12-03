a=int(input("enter start year:"))
b=int(input("enter end year:"))
for i in range(a,b+1):
    if i % 4==0:
        print(i)
