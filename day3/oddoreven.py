l=list(map(int,input("enter the value").split()))
s=0
c=0
for i in l:
    if i%2==0:
        c+=1
    else:
        s+=1
print("even",c);
print("odd",s);
