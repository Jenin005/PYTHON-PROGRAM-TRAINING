a=int(input("Enter Value of A "));
b=int(input("Enter Value of B "));
c=int(input("Enter Value of C "));
d=int(input("Enter Value of D "));
if(a>=b and a>=c and a>=d):
    print("A is Largest");
elif(b>=c and b>=d):
    print("B is Largest");
elif(c>=d):
    print("C is Largest");
else:
    print("D is Largest");
