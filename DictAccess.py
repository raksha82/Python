l = {1 : "Raksha" ,  2 : "Rakshan" , 3 : "Kavitha" , 4 : "Saranya" , 5 : "Sangeetha" , 6 :"Varun" , 7 : "Udhaya" , 8 : "Keerthan" , 9 : "Vasuki" , 10 : "Kumar"}

try :
   index = int(input("Enter the index no :"))
   print("Employee Name :" , l[index])
   
except ValueError:
       print("Enter the Valid Dataype , Only Numbers is allowed")
       
except KeyError:
      print("Enter the Valid index")
      
      
finally :
    print("Thank you!")
