s = 'mahendrasinghdhoni'
name = list(s)
j = 0 
while j < len(name):
    letter = name[j]
    count = 1
    i = j+1
    if letter != '*':
        while i < len(name):
            if letter == name[i]:
                name[i] = '*'
                count+=1
            i+=1
        print(letter, 'appeared for ', count, 'time(s)')
    j+=1
