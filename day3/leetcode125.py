t=input("enter the text")
t=t.lower();
t=t.replace(" ","")
rev=t[::-1]
if rev==t:
    print(rev)
    print(" Valid palindrome")
else:
    print(rev)
    print("Invalid")