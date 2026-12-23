l = [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 ,90]

key = int(input("Enter the Key to search:"))
min = 0
max =len(l) -1


while min<=max:
      mid = (min + max) // 2
      if l[mid] == key :
         print("Key found at ",mid," position")
         break
      elif key>l[mid] :
            min = mid+1
      else :
            max = mid-1
            
else :
   print("Key not Found")
