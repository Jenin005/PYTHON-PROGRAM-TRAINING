n=int(input("enter the number"))
sqr= n*n;
digits=len(str(n))
right=sqr%(10**digits)
left=sqr//(10**digits)

if left+right==n:
    print("kepreker");
else:
    print("not");
