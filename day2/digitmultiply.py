n=int(input("enter the number"))
i=1
while(n>0):
    m=n%10
    i=i*m
    n=n//10;
print(i)