name = "aakash "

count =1
first_letter=name[0]

i=1
while i < len(name) :
    if first_letter == name[i] :
        count += 1
    i += 1

print("No of times the letter " , first_letter , " present in name:",count)
