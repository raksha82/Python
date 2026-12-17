try :

    no1 = int(input("Enter the Number 1 :"))
    no2 = int(input("Enter the Number 2 :"))

    print("**********************************")
    print("Available Operations")
    print("**********************************")

    print()

    print("1.Addition \n2.Subtraction \n3.Multiplication \n4.Division")
    
    option = int(input("Now select the option from Given List :"))
    match option:
    
        case 1 :
                print("Addition : " , no1+no2)
        case 2 :
                print("Subtraction : " , no1-no2)
                
        case 3 :
                print("Multiplication : " , no1*no2)
                
        case 4 :
                print("Division : " , no1/no2)
        
        case _ :
                print("Choose the Right Option")


except ZeroDivisionError :
        print(" The Variable 'Number 2' should not be zero")
        
except ValueError :
    print("Enter the valid Datatype , Only Numbers are Allowed ")
    
    
    
finally :
    print("Thank You !!")

