import re

sentence = "My mobile number is 9898123456"

result = re.search(r"\d{10}" , sentence)

print(result.group())
