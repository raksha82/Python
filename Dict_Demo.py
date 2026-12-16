marks_dict = {}  #Creating a Empty Dictionary

marks_dict["Ramesh"] = [23 , 67 , 89, 100 ,12 ]
marks_dict["Suresh"] = [67 , 99 , 57 , 93 ]

print(marks_dict)
print(marks_dict["Ramesh"])


# First Highest Mark of Ramesh 

high=0
for mark in marks_dict["Ramesh"] :
    if mark > high :
       high = mark


print("Highest mark of Ramesh: " , high)



# Second Highest Mark 

high=0
s_high = 0
for mark in marks_dict["Ramesh"] :
    if mark > high :
       s_high = high
       high = mark
    else :
       if mark > s_high and mark != high :
          s_high = mark

print("Second Highest mark of Ramesh: " , s_high)
       



# Lowest Mark of Ramesh
low=1000
for mark in marks_dict["Ramesh"] :
    if mark < low :
       low = mark


print("Lowest mark of Ramesh: " , low)



# Second Lowest Mark of Ramesh
low=1000
s_low=1000
for mark in marks_dict["Ramesh"] :
    if mark < low :
       s_low = low
       low = mark
    else :
       if mark < s_low and mark != low :
          s_low = mark


print("Second Lowest mark of Ramesh: " , s_low)




# Total Marks 

sum = 0 
count = 0
for mark in marks_dict["Ramesh"] :
    sum += mark
    count += 1


print("Total Marks of Ramesh : " , sum)


# Percentage

percentage = sum / count
print("Percentage of Ramesh : " , percentage)


# Centum 

count = 0
for mark in marks_dict["Ramesh"] :
    if mark == 100 :
       count += 1

if count > 0 :
   print("He secured " , count , " centum")

else :
   print("No centum")


# Check All the marks are above 60
above_sixty = 0
for mark in marks_dict["Ramesh"] :
    if mark < 60  :
       above_sixty += 1
       

if above_sixty > 0 :
    if above_sixty == 1:
       print(above_sixty , " mark is not  Above 60")
    else :
       print(above_sixty , " marks are not  Above 60")
     

else :
    print("All the marks are Above 60")

 
   

tel = {'jack': 4098, 'sape': 4139}
tel['guido'] = 4127
tel['guido'] = 4127
print(tel)
tel['guido'] = 4199
print(tel)

print(tel['jack'])  


empty_dict = {}

employee = {'name':'raja','exp':5, 'city':'chennai'}
print(employee)

empty_dict = {}

employee = {'name':'raja','exp':5, 'city':'chennai'}
print(employee)

print(employee['name'])
employee['name'] = 'bala'
print(employee)


    