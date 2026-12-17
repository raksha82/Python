f = open("abcd.txt", "w") 

print(f.name)
print(f.mode)
print(f.readable())
print(f.writable())
print(f.closed)




f = open("abcd.txt", "w")
f.write("Sunday is Holiday\n")
f.write("Monday is Working Day\n")
f.write("Wednesday\n")


f = open("abcd.txt", "r")
lines = f.readlines()
line_count = 0
words_count = 0
print(type(lines))
for line in lines:
    l = line.split(" ")
    words_count = words_count + len(l)
    #print(line, end=' ')
    line_count +=1
f.close()

print(line_count)
print(words_count)

f = open("abcd.txt", "r")
lines = f.readlines()
count=0
for line in lines:
    for i in line:
      count = count+1
      print(i)

print("No of character in Text : " , count)
f.close()
