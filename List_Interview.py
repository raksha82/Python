l=[10 , 40 , 70 , 50 ]

max=l[0]
s_max=l[0]

for item in l:
    if item>max:
       s_max=max
       max=item
    else:
       if item>s_max and item !=max:
          s_max=item


print("First Maximum :" , max)
print("Second Maximum :" , s_max)