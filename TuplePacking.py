t = 10,20,30, 'ABCD', True, 5.2
print(type(t))
print(len(t))
#print(t[0])
#print(t[1])

e1, e2, e3, e4, e5,e6 = t #Unpacking

print(e4)
print(e6)

t2 = e1,e5,e6 #Packing
print(t2)

elem1, elem2 ,*_ = t
print(elem1)