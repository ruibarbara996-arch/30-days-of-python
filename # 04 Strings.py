# 04 Strings

#1
print("Thirty" + " " "Days" + " " + "Of" + " " "Python")
#2
print( "Coding" + " " + "For" + " " + "All")
#3 and #4
company = "Coding For All"
print(company)
#5
print(len(company))
#6
print(company.upper())
#7
print(company.lower())
#8
print(company.capitalize())
print(company.title())
print(company.swapcase())
#9
print(company.split()[0])
#10
print("Coding" in company)
#11
print(company.replace("Coding", "Python"))
#12
print("Python for Everyone".replace("Everyone","All"))
#13
print(company.split(" "))
#14
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(", "))
#15
print(company[0])
#16
print(company[-1])
#17
print(company[10])
#18
print("".join(word[0] for word in "Python For Everyone".split()))
#19
print("".join(word[0] for word in "Coding For All".split()))
#20
company = "Coding For All"
print(company.find("C"))
#21
print(company.find("F"))
#22
print("Coding for all people".rfind("l"))
#23
sentence = "ou cannot end a sentence with because because because is a conjunction"
print(sentence.find("because"))
#24
print(sentence.rfind("because"))
#25#26#27
sentence_two = "You cannot end a sentence with because because because is a conjunction"
last_end = sentence_two.rindex('because') + len('because') 
first=sentence_two.index("because")
phrase = sentence_two[first:last_end]
#28
sentence_two = "You cannot end a sentence with because because because is a conjunction"
print(sentence_two.startswith("Coding"))
#29
sentence_two = "You cannot end a sentence with because because because is a conjunction"
print(sentence_two.endswith("coding"))
#30
print("   Coding For All      ".strip())
#31
test_phrase_1 = "30DaysOfPython"
print(test_phrase_1.isidentifier())
test_phrase_2 = "thirty_days_of_python"
print(test_phrase_2.isidentifier())
#32
the_list = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
the_h_addition = "# ".join(the_list)
print(the_h_addition)
#33
print("I am enjoying this challenge \n I just wonder what is next.")
#34
print("Name\tAge\tCountry\tCity")
print("Rui\t30\tPortugal\tBraga")
#35
radius = 10
area =3.14 * radius **2
sentence_radius = "The area of a cricle with radius {} is {} meters square".format(radius, area)
print(sentence_radius)
#36
a=8
b=6
print(("{}+{}={}").format(a,b,a+b))
print(("{}-{}={}").format(a,b,a-b))
print(("{}*{}={}").format(a,b,a*b))
print(("{}/{}={}").format(a,b,a/b))
print(("{}//{}={}").format(a,b,a//b))
print(("{}**{}={}").format(a,b,a**b))