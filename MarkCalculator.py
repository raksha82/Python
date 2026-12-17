try :

    no1 = int(input("Enter the Mark1:"))
    no2 = int(input("Enter the Mark2:"))
    no3 = int(input("Enter the Mark3:"))
    no4 = int(input("Enter the Mark4:"))
    no5 = int(input("Enter the Mark5:"))
    total = int(input("Enter the No of Subjects: "))
    sum = no1+no2+no3+no4+no5
    average = sum/total
    print("Average : " , average)

except ValueError :
    print("Enter the valid Datatype , Only Numbers are Allowed ")
    
except ZeroDivisionError:
    print("While calculating Average , The 'total' variable should not be Zero")
