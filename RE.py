import re

sentence = "My mobile number is 9898123456"

result = re.search(r"\d{10}" , sentence)

print(result.group())


print()

sent = "Virat 100 , Dhoni 60 , Rohit78"

result = re.findall(r"\d+" , sent)

print(result)
