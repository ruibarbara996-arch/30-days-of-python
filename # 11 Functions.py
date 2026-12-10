# 11 Functions

#1 
def add_two_numbers(num_a,num_b):
    numbers_sum = num_a +num_b
    return numbers_sum
print(add_two_numbers(2,4))

#2
from math import pi

def area_of_circle (radius):
    area = pi *radius**2
    return area
print(area_of_circle(4))

#3
def add_all_nums(*nums):
    total = 0
    for n in nums:
        if isinstance(n, bool) or not isinstance(n,(int, float)):
            raise TypeError(f'Error {n!r} is not a number')
        total +=n
    return total
print(add_all_nums(1,2,3))

#4
def convert_celsius_to_fahrenheit(c):
    return (c*9/5) + 32
print(convert_celsius_to_fahrenheit(25))

#5
def check_season(month):
    if month in ['March','April','May']:
        print('Spring')
    elif month in ['December', 'January','February']:
        print('Winter')
    elif month in ['June','July', 'August']:
        print ('Summer')
    elif month in ['September','October','November']:
        print ('Autumn')
    else:
        print('Please chose a valid month of the year.')
    return
print(check_season('May'))

#6
def calculate_slope(x1,x2,y1,y2):
    return (y2-y1)/(x2-x1)
print('The slope is: ', calculate_slope(3,4,2,6))

#7
from math import sqrt

def solve_quadratic_eqn(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return set()
    return {(-b + sqrt(d)) / (2 * a), (-b - sqrt(d)) / (2 * a)}
    
#8
def print_list(items):
    for item in items:
        print(items)

#9
def reverse_list(items):
    new_list = []
    for item in reversed(items):
        new_list.append(item)
    return new_list

#10
def capitalize_list_items(items):
    return [str(i).capitalize() for i in items]

#11
def add_item(item, items):
    items.append(item)
    return items

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(add_item('Meat', food_stuff))

#12
def remove_item(item,items):
    items.remove(item)
    return items

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item('Milk',food_stuff))

#13
def sum_of_numbers(n):
    return sum(range(0, n+1))
print(sum_of_numbers(10))

#even_numbers = sum(n for n in range(0,101) if n%2==0)
#odd_numbers = sum(n for n in range(0,101) if n%2==1)

#14
def sum_of_odds (n):
    return sum( i for i in range(0, n+1) if n%2 !=0)

#15
def sum_of_even(n):
    return sum(i for i in range(0, n+1) if n%2==0)

##Level 2##
#1
def evens_and_odds(n):
    evens = len([i for i in range(0,n+1) if i%2==0])
    odds = n + 1 - evens
    return f'The number of even numbers is {evens}. And for odds is {odds}'
print(evens_and_odds(100))

#1
def factorial_number(n):
    if n <0:
        raise ValueError ('The factorial has to be a whole non-negative number')
    result = 1
    for i in range(2,n+1):
        result *=i
    return result
print(factorial_number(1))

#2
def is_empty(n):
    return len(n)==0

#3
from collections import Counter
from math import sqrt


def calculate_mean(n):
    return [sum(n)/len(n)]

def calculate_median(data):
    s = sorted(data)
    mid = len(s)//2
    return s[mid] if len(s)%2 else (s[mid - 1] + s[mid]) / 2

def calculate_mode(data):
    return Counter(data).most_common(1)[0][0]

def calculate_range(data):
    return max(data)-min(data)

def calculate_variance(data):
    m = calculate_mean(data)
    return sum((x - m)**2 for x in data)/len(data)

def calculate_std(data):
    return sqrt(calculate_variance(data))

#4
def greet(name=None):
    if not name:
        return('Hello, Guest!')
    else:
        return print(f'Hello, {name}!!')

#5
def show_args(**kwargs):
    for key, value in kwargs.items():
        print(key, value)


##Level 3##

import keyword
from collections import Counter

# 1
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 2
def all_unique(items):
    return len(items) == len(set(items)) 

# 3
def same_type(items):
    return len({type(x) for x in items}) <= 1

# 4
def is_valid_variable(name):
    return name.isidentifier() and not keyword.iskeyword(name)