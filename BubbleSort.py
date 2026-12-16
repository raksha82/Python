l=[5 , 1 , 4 , 2 , 8]


for i in range(len(l)):
    for j in range(len(l)-1):
        if l[j] > l[j+1] :
           temp=l[j]
           l[j]=l[j+1]
           l[j+1] =temp
        
print(l)


l = [50,40,30,20,10]
print(l)
i = 0
j = 1
while j < len(l):
  while i < len(l)-j:
    if l[i] > l[i+1]:
        l[i], l[i+1] = l[i+1], l[i]
    print(l)
    i+=1
print(l)
print(l[-j])
j+=1
