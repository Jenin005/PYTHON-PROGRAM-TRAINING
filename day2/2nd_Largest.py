a=int(input("Enter Value of A "));
b=int(input("Enter Value of B "));
c=int(input("Enter Value of C "));
if(a>=b and a<=c) or(a<=b and a>=c):
    print("2nd Largest : ",a);
elif(b>=c and b<=a) or(b<=c and b>=a) :
    print("2nd Largest : ",b);
else:
    print("2nd Largest : ",c);