products=input("enter the list of product ids:").split()
all_ids=set(products)
dulpicate=set()

#find duplicate

for i in products:
    if products.count(id)>1:
        dulpicate.add(id)

lost_ids=all_ids-dulpicate
print("Lost Product ids: ",lost_ids)