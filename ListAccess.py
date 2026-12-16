l = [ "Raksha" , "Rakshan" , "Kavitha" , "Saranya" , "Sangeetha" , "Varun" , "Udhaya" , "Keerthan" , "Vasuki" , "Kumar"]

try :
   index = int(input("Enter the index no :"))
   print("Student Name :" , l[index])
   
except ValueError:
       print("Enter the Valid Dataype , Only Numbers is allowed")
       
except IndexError:
      print("Enter the Valid index")
      
      
finally :
    print("Thank you!")
