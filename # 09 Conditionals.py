# 09 Conditionals

##Level 1##

#1
age=int(input("Enter your age: "))

if age >= 18:
    print('You are old enough to learn to drive.')
else:
    print(f'You need {18-age} more years to learn to drive.')

#2

my_age = 30
your_age=int(input('Enter your age: '))

if my_age < your_age:
    print(f'You are {your_age} years old than me')
elif my_age > your_age: 
    print(f'Im older than you {your_age} years...')
else:
    print('Guese we are the same age')

#3
a=int(input('Enter a number "a": '))
b=int(input('Enter a number "b": '))

if a>b:
    print('The variable "a" is greater than "b".')
elif a<b:
    print('The variable "a" is lesser than "b".')
else:
    print('The variable of "a" is equal to "b')

##Level 2##

#1
grade = int(input('How much did you score in the test? '))

if 90 <= grade <= 100:
    print('CONGRATS!! You scored an A!!')
elif 80 <= grade <= 89:
    print('You scored a B!!!')
elif 70 <= grade <= 79:
    print('You scored a C!!!')
elif 60 <= grade <= 69:
    print('You scored a D!!!')
else:
    print('Man,I guess you scored an F... Next time you will get an A!')

#2    
Autumn= ['September','October','November']
Winter= ['December', 'January','February']
Spring= ['March','April','May']
Summer= ['June','July', 'August']

month = str(input('Enter your month birthday: ').strip().capitalize())

if month in Autumn:
    print('You were born in the Autumn')
elif month in Winter:
    print('You were born in the Winter')
elif month in Spring:
    print('You were born in the Spring')
elif month in Summer:
    print('You were born in the Summer')
else:
    print('Pls correctly type month from the Plante Earth in English')

#3

fruits =['banana', 'orange', 'mango', 'lemon']
fruit = input('What is the fruit that you want?').lower()

if fruit in fruits:
    print('That fruit already exist in the list')
else:
    fruits.append(fruit)
    print(fruits)

##Level 3##

#1
person = {
    'first_name': 'Rui',
    'last_name': 'Bárbara Macedo',
    'gender': 'Male',
    'marital_status': 'Single',
    'skills': ['Sales', 'Python', 'MEDDICC Sales', 'SaaS','API'],
    'country': 'Portugal',
    'city': 'Braga',
    'address': 'Rua F. Gulbenkian, 4710, Braga',
}

# 2
if 'skills' in person:
    skills = person['skills']
    middle_skill = skills[len(skills) // 2]
    print(middle_skill)

#3 and #4
s = set(skills)
if s == {"Sales", "SaaS"}:
        print("He is a Tech Sales")
elif {"API", "Python"} <= s:
        print("He is a fullstack developer")
else:
    print("He is still figuring it out")

#5
if person['marital_status'] == 'Married' and person['country'] == 'Finland':
    print(f'This person is married and lives in Finland')
else:
    print(f'This person, actually is {person["marital_status"]} and lives in {person["country"]}')