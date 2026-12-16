#ListDuplicate.py

# To remove duplicates from list and store it in a new list


# WAY 1 ::

l1 = [10 , 20 , 30 , 40 , 50 , 30 , 20 , 60 , 80]
l2 =[]

for element in l1 :
    if element not in l2 :
         l2.append(element)



print("List with Duplicates : " , l1)
print("List without Duplicates: " , l2)




# WAY 2 ::

ll1  = [100 , 200 , 300 , 400 , 200 , 500 , 100 , 700]

ll2 = set(ll1)



print("List with Duplicates : " , ll1)
print("List without Duplicates: " , ll2)