a = 20
b = 5

print()
print("******************")
print("Value of a :" , a)
print("Value of b :" , b)
print("******************")
print()

print ("Available Operations ")
print ("1 . Addition ")
print ("2. Subtraction")
print ("3. Multiplication")
print ("4. Division")

print()

expression = int(input("Choose the option from the above list : "))

print()

match expression:

      case 1 :
           print("Addition of a and b = " , a+b)

      case 2 :
           print("Subtraction of a and b = " , a-b)

      case 3 :
           print("Multiplication of a and b = " , a*b)

      case 4 :
           print("Division of a and b = " , a//b)

      case _ :
           print("Choose the right option ")
