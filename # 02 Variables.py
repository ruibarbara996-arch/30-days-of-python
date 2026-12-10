# 02 Variables

#Exercise 1

first_name = "Rui"                      #4
last_name = "Bárbara"                   #5
country = "Portugal"                    #6
city = "Braga"                          #7
age = 30                                #8
year = 2026                             #9
is_married = False                      #10
is_true = True                          #11
is_light_on = True                      #12

first_name, last_name, country, age, is_married, is_true ,is_light_on = "Rui", "Bárbara", "Portugal", 30, False, True, True #13

#Exercise 2

for variable in (first_name, 
                 last_name, 
                 country, 
                 age, 
                 is_married, 
                 is_true,
                 is_light_on):              
    print(variable,type(variable))          #1

print(len(first_name))                      #2
print(len(first_name) < len(last_name))     #3

num_one, num_two = 5, 4                     #4
total = num_one + num_two                   #5
diff = num_two - num_one                    #6
product = num_two * num_one                 #7
division = num_one / num_two                #8
remainder = num_two % num_one               #9
exp = num_one**num_two                      #10
floor_division = num_one // num_two         #11

from math import pi #12
radius = 30
area_of_circle = pi * (radius**2)
circum_of_circle = 2*pi * radius

r=float(input("What's the radius of the circle: "))
print("Area: ", pi * r**2)

user_first_name = input("Enter first name: ") #13
user_last_name = input("Enter last name: ")
user_country = input("Enter country: ")
user_age = input("Enter age: ")

help("keywords") #14