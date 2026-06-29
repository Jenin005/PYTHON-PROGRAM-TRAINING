tuple_list=eval(input("enter the list"))
k=int(input("enter the index"))
product=1
for tup in tuple_list:
    product=product*tup[k]
print(f"product:{k}: {product}")