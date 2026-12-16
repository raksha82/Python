#credit_card_validator


print("********************************")
print("Welcome to Credit Card Validator")
print("********************************")


credit_number = int(input("Enter your credit card number :"))


num = credit_number
total_sum=0
count = 1

while num > 0:
    digit = num % 10
    num = num // 10

    if count % 2 == 0:
       digit = digit*2

    if digit > 9 :
       sum=0
             
       first = digit % 10
       
       sum += first
      
       digit = digit // 10
       
       sum += digit
       digit = sum
        
    total_sum += digit
    count += 1


print("Total Sum: " ,total_sum)

    

if(total_sum % 10 == 0):
  print(credit_number ," is a valid card")

else:
  print(credit_number , " is not a valid card")


