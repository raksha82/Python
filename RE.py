import re

sentence = "My mobile number is 9898123456"

result = re.search(r"\d{10}" , sentence)

print(result.group())


print()

sent = "Virat 100 , Dhoni 60 , Rohit78"

result = re.findall(r"\d+" , sent)

print(result)


#Check whether the sentence is starts with this

text = "Virat is my Favourite"

print(re.match("Virat", text))



sentence = "Chennai Velachery 600042, Reach me at 9876543210."
result = re.findall(r"\b[1-9]\d{5}\b", sentence)
result1 = re.findall(r"\b[6-9]\d{9}\b", sentence)
result2 = re.findall(r"\b(?:[1-9]\d{5}|[6-9]\d{9})\b" , sentence)
print(result)
print(result1)
print(result2)


print(re.findall(r"[a-zA-Z]+" , sentence))
