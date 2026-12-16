# DivisionCalculator.py



try:
   no1 = int(input("Enter the Number 1 :"))
   no2 = int(input("Enter the Number 2 :"))
   print(no1//no2)
  
except ZeroDivisionError :
       print("Error : Check the number 2 , Number 2 Should not be Zero")
       
except ValueError :
       print("Error : Enter the Valid Data , Only Numbers is allowed")
       
finally :
      print("Calculated")



