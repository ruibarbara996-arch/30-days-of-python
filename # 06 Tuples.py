# 06 Tuples

#1
empty_tpl = ()
#2
imagine_brothers =("Roseta", "Luna")
imagine_sisters = ("Altair", "Ezio")
#3
imagine_siblings = imagine_sisters + imagine_brothers
#4
print(len(imagine_siblings))
#5
family_members = list(imagine_siblings) + ["Father", "Mother"]
family_members = tuple(family_members)

#========================
#1
siblings, father, mother = family_members
print(siblings, father, mother)

#2
fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
animal_products = ('milk', 'yogurt', 'cheese', 'meat')
food_stuff_tp = fruits+vegetables+animal_products

#3
food_stuff_lt = list(food_stuff_tp)
#4
n = len(food_stuff_lt)
mid = n//2
print(food_stuff_lt[mid] if n % 2 else food_stuff_lt[mid - 1:mid + 1])
#5
print(food_stuff_lt[:3], food_stuff_lt[-3:])
#6
del food_stuff_lt
del food_stuff_tp
#7
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)