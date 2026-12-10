# 08 Dictionaries

#1
dog = {}
#2
dog ['name'] =  'Rosco'
dog ['breed'] ='bulldog'
dog ['legs'] = 'long'
dog ['age'] = '7 years'
#3
student = {
    'first_name': 'Rui',
    'last_name': 'Bárbara Macedo',
    'gender': 'Male',
    'marital_status': 'Single',
    'skills' : ['Sales','Python','MEDDICC Sales'],
    'country' : 'Portugal',
    'city': 'Braga',
    'address' : 'Rua F. Gulbenkien, 4710, Braga',
}
#4
print(len(student))
#5
skills = student['skills']
print(skills,type(skills))
#6
student['skills'].extend(['SalesForce CRM','Real Estate'])
print(student)
#7
print(list(student.keys()))
#8
print(list(student.values()))
#9
print(list(student.items()))
#10
student.popitem()
#11
del dog