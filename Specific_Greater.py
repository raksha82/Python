# Specific_Greater.py


l =[10 ,  20 , 30 , 15 ,  17 , 23 ,  89 , 45]

result = filter (lambda no : no >20 , l)

print(list(result))



# print names with exact 5 letters

names = ['Ajith' , 'Vijay' , 'SivaKarthikeyan' , 'Soori' , 'Suriya' ,'Shiva' ]

result = filter (lambda name : len(name) == 5 , names)
print(list(result)) 


#Add Mr in each names
names = ['Ajith' , 'Vijay' , 'SivaKarthikeyan' , 'Soori' , 'Suriya' ,'Shiva' ]

result = map (lambda name : 'Mr. '+name , names)
print(list(result))