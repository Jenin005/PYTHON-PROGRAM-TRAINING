m=float(input("Enter the Ticket Price\n"))
n=int(input("Enter Tickets\n"))
print("Category\n1:Student\n2:Person")
p=int(input("Select the Category\n"))
a=float(0);
dis=0;
stud=0;
total=n*m;
if(n>=15 and p==1):
    a=total*.75
    dis=total*.2
    stud=total*0.05;
elif(n<15 and p==1):
    a=total*.95
    stud=total*.05;
elif(n>=15):
    a=total*.8
    dis=total*.2;
else:
    a=total;
print("TOTAL AMOUNT : Rs",total)
print("AMOUNT TO PAY : Rs",a);
print("Max ticket Discount : Rs",dis);
print("Student Discount : Rs",stud);
