# CountCharacter.py

bird = "Wood Pecker"

#Counting Number of Characters in the String

print("String: " , bird)
print()

#Using Built in method

print("Using Len()")
print("Number of Characters : " , len(bird))
print()


#Without Built in method

print("Without built in Method")
i=0
for letter in bird :
    i += 1
    
print("Number of Characters :", i)
