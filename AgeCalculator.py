# AgeCalculator.py

try:
   no1 = int(input("Enter your birth year : "))
   no2 = 2026
   if no1 >  no2:
      raise KeyError 
   age = no2 - no1
   print("Your Age is : " , age)
   
except KeyError :
       print("Birth year Cannot be Greater than Current year")
       
except ValueError :
       print("Enter the valid Data , Only numbers is allowed ")
       
finally :
      print("Thank you for using the application ")
