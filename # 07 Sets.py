# 07 Sets

# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]


##Level 1##

#1
print(len(it_companies))
#2
it_companies.add("Twitter")
#3
it_companies.update(["Nvidia","Marvell"])
#4
it_companies.pop()
#5
#The command remove, takes the item of the set completly and does not consider it on any future operations
# The discard command keeps the item in the set for future operations, but does not consider that item during the current operation
# remove() raises KeyError if the item is missing; discard() does not.
print(it_companies)


##Level 2##

#1
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
print(A| B)
#2
print(A|B)
#3
A.issubset(B)
#4
A.isdisjoint(B)
#5
print(A.union(B)==B.union(A))
#6
print(A^B)
#7
del A,B

## Level 3 ##

#1
age = [22, 19, 24, 25, 26, 24, 25, 24]
age_set=set(age)

n_set=len(age_set)

if len(age)>n_set:
    print('Lenght of the list is small')

elif len(age)<n_set:
    print('Lenght of the set is bigger')
else:
    print('The lenght of the set and list are equal')

print(len(age), len(set(age)))  
# the list is bigger (duplicates)


#2
# string: ordered, immutable text. 
# list: ordered, mutable, allows duplicates.
# tuple: ordered, immutable. 
# set: unordered, mutable, unique items only.
# dictionary: unordered, modifiable paired (key: value) data type.

#3
text ='I am a teacher and I love to inspire and teach people.'
print(len(set(text.replace('.','').split())))
