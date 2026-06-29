n=float(input("Level of rain in mm:"))
if(n>=10):
    print("Heavy Rain");
elif(n>=5):
    print("Moderate Rain");
elif(n>=1):
    print("Light Rain");
elif(n<0):
    print("Error");
else:
    print("No Rain");
