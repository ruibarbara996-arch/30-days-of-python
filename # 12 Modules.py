# 12 Modules

import random
import string

#1
def random_user_id(lenght=6):
    characters= string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(lenght)) 

print(random_user_id())

#2
def user_id_gen_by_user():
    lenght=int(input('State the number of characters: '))
    count =int(input('Now, state the number of IDs: ' ))
    return '\n'.join(random_user_id(lenght) for _ in range(count))
print(user_id_gen_by_user())

#3
import random
import string

def rgb_color_gen():
    r,g,b = (random.randint(0,255) for _ in range(3))
    return f'RGB: {r},{g},{b}'
print(rgb_color_gen())

##Level2##
#1
import random
import string

def hexa_color():
    return "#" + "".join(random.choice("0123456789abcdef") for _ in range(6))


def list_of_hexa_colors(n):
    return [hexa_color() for _ in range(n)]

#2
def list_of_rgb_colours(n):
    return [rgb_color_gen() for _ in range(n)]

#3
def generate_colors(kind,n):
    if kind == 'hexa':
        return list_of_hexa_colors(n)
    if kind == 'rgb':
        return list_of_rgb_colours(n)
    else:
        raise ValueError('The kink must "hexa" or "rgb"')

print(generate_colors('hexa',3))

##Level 3##

#1

import random
import string

def shuffle_list(items):
    result = items [:]
    random.shuffle(result)
    return result

#2
def seven_random():
    return random.sample(range(10),7)

