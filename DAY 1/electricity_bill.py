n=float(input("units:"))
if (n>200):
    bill=((100*1.5)+(100*2.50)+(n-200)*4);
elif (n>100):
    bill=((100*1.5)+(n-100*2.50));
elif(n>0):
    bill=(n*1.5);
else :
    bill=0;
print(bill)
