s = int(input("Enter an amount: "))
c1 = s//100;
s=s%100;
c2 = s//50;
s=s%50;
c3 = s//20;
s=s%20;
c4 =    s//10;
s=s%10;
c5 = s//5;
s=s%5;
c6 = s//2;
s=s%2;
c7 = s//1;
print("Total number of notes: ", c1 + c2 + c3 + c4 + c5 + c6 + c7)