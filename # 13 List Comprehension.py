# 13 List Comprehension

#1
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_numbers = [i for i in numbers if i>=0]
print(negative_numbers)

#2
list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list =[number for row in list_of_lists for number in row]
print(flattened_list)

#3
numbers =[(i, i**1, i**2, i**3, i**4, i**5) for i in range(11)]
print("\n".join(map(str, numbers)))

#4
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
result=[[country.upper(), country[:3].upper(), city.upper()]
    for [(country, city)] in countries]
print(result)

#5
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
result=([{'country: ', country.upper(), 'city: ', city.upper()} for [(country, city)] in countries])
print('['+',\n'.join(map(str,result))+']')

#6
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
print ([f'{first} {last}' for [(first,last)] in names])

#7
slope = lambda x1,x2,y1,y2: (y2-y1)/(x2-x1)
y_intersect = lambda x,y,m: y-m*x
print(slope(0,-2,1,0),y_intersect(4,4,5))