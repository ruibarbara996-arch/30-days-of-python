# 14 Higher Order Functions

from functools import reduce

##Level1##

#1
# map applies a function to every item; 
# filter keeps the items for which the function returns True; 
# reduce folds the whole iterable into a single value.

#2

# A higher order function takes/returns functions; 
# a closure is an inner function that remembers its enclosing scope; 
# a decorator wraps a function to extend its behaviour.

#3
numbers = [1, 2, 3, 4, 5]

def square(x):
    return x**2
numbers_squared=map(square,numbers)
print(list(numbers_squared))

def is_even(num):
    if num %2 ==0:
        return True
    return False
even_numbers=filter(is_even, numbers)
print(list(even_numbers))

numbers_str = ['1', '2', '3', '4', '5']  # iterable
def add_two_nums(x, y):
    return int(x) + int(y)

total = reduce(add_two_nums, numbers_str)
print(total)    # 15

#4 #5 #6
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def call(fn,items):
    return list(fn(items))

for c in countries: print(c)
for n in names: print(n)
for nm in numbers: print(nm)

##Level 2##

from functools import reduce
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#1
print(list(map(str.upper,countries)))
#2
print(list(map(lambda x: x**2,numbers)))
#3
print(list(map(str.upper, names)))
#4
print(list(filter(lambda c:'land' not in c, countries)))
#5
print(list(filter(lambda c: len(c) == 6, countries)))
#6
print(list(filter(lambda c: len(c) >= 6, countries)))
#7
print(list(filter(lambda c: c.startswith ('E'),countries)))
#8
print(reduce(lambda a,b: a+b, map(lambda x: x**2, filter(lambda x: x%2==0,numbers))))
#9
def get_string_lists(list):
    return [item for item in list if isinstance(item,str)]
#10
total_addition=reduce(lambda y,x: x+y, numbers)
#11
sentence= reduce(lambda acc,c: f'{acc}, and {c}' if c==countries[-1] else f'{acc},{c}',countries) + ' are north European countries'
print(sentence)
#12
import sys
sys.path.append("/Users/ruibarbara/VS Code Projects/30 Days to Learn Python")

from countries import countries
from collections import Counter

def categorize_countries(pattern):
    return [c for c in countries if c.lower().endswith(pattern)]

print(categorize_countries('land'))
print(categorize_countries('ia'))
print(categorize_countries('island'))
print(categorize_countries('stan'))

#13
def count_by_first_letter(names):
    return dict(Counter(name[0].upper() for name in names))
#14
def get_first_ten_countries(countries):
    return countries [:10]
#15
def get_last_ten_countries(countries):
    return countries [-10:]

##Level 3##
from countries_data import countries_data

def sort_countries(data, key, reverse=False):
    return sorted(data, key=lambda c: c[key], reverse=reverse)

by_name = sort_countries(countries_data, "name")
by_capital = sort_countries(countries_data, "capital")
by_population = sort_countries(countries_data, "population", reverse=True)

print([c["name"] for c in by_name[:5]])
print([c["capital"] for c in by_capital[:5]])
print([(c["name"], c["population"]) for c in by_population[:5]])