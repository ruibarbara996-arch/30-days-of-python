# 03 Operators


#1, 2, 3
age = 30
height = 1.71
complex = 1+1j 

#4
base =float(input("Enter the base of the triangle: "))
beight = float(input("Enter the height of the triangle: "))
print("The are of the traingle is: ",0.5*base*height)

#5
side_a =float(input("Enter side A for the triangle:")) 
side_b =float(input("Enter side B for the triangle:"))
side_c =float(input("Enter side C for the triangle:"))
print("The perimeter of the triangle is:", side_a+side_b+side_c)

#6
lenght = float(input("Enter the lenght of the rectangle: "))
width=float(input("Enter the width of the rectangle: "))
print("The perimeter of the rectangle is: ", 2*(lenght+width))

#7
from math import pi
radius = float(input("Radius: "))
print("Area of the circle: ", pi*radius*radius)
print("Circumference of the circle: ", 2*pi*radius)

#8 - Review
slope=2
y_intercept = -2 
x_intercept = y_intercept /slope
print(slope, x_intercept, y_intercept)

#9 - Review
from math import sqrt
x1, y1, x2, y2 = 2, 2, 6, 10
slope_2 = y2-y1/x2-x1
distance = sqrt((x2-x1)**2 -(y2-y1)**2)
print(slope_2, distance)

#10 - Review
print(slope<slope_2, slope>slope_2, slope_2==slope )


#11 - Review
for x in range(10, -5):
    y = x**2 + 6*x +9
    print(x,y)
print("y = 0 at x =", -3)

#12
print(len("python")!=len("dragon"))

#13
print( "on" in "python" and "on" in "dragon" )

#14
print("jargon" in "I hope this course is not full of jargon")

#15
print("on" not in "dragon" and "on" not in "python")

#16
x=len("python")
print(str(float(x)))

#17
n = 6
if n%2 != 1:
    print("The number n is a even number")
else:
    print("The number n is an odd number")

#18
print(7//3 == int(2.7))

#19
print(type("10") == type(10))

#20
print(int(float("9.8")) == 10)

#21
hours=float(input("Hours: "))
rate_per_hour=float(input("Rate per hour"))
weakly_earning=5*hours*rate_per_hour
weeks_in_month=4

print("Your weakly earning is: ", weakly_earning)
print("And your monthly salary is: ", weakly_earning*weeks_in_month)

#22
number_years=int(input("Enter number of years: "))
number_of_seconds = number_years * (365*24*60)

print("You have lived for: ", number_of_seconds, end=".")

#23
for i in range(1,6):
    print(i, i, i**2, i**3, i**4)