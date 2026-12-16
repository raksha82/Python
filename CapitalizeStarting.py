sen = "today is sunday "
result=""

i=0
while i < len(sen) :
    if i == 0 or sen[i-1] == ' ' :
       result += sen[i].upper()
    else:
       result += sen[i]
    i += 1

print(result) 