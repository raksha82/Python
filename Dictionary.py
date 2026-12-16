score = {"dhoni" : 90 , "Virat" : 108 , "Rohit" : 67 }

print(score)
print(type(score))
print(score["Virat"])


score["Rahul"] = 80

print(score)


score["Rahul"] = 150

print(score)

print(score[Virat]) # It will throw a Nameerror
print(score["Siraj"])  # It will throw a Keyerror



