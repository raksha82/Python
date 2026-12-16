import keyword

print("Standard keywords ")

for i in range(0, len(keyword.kwlist)):
    print(i+1 ,"-" ,keyword.kwlist[i])

print("Total standard keywords:", len(keyword.kwlist))


print("Soft Keywords")

for i in range (0, len(keyword.softkwlist)):
    print(i+1 ,"-",keyword.softkwlist[i])


print("Total soft keywords:", len(keyword.softkwlist))
