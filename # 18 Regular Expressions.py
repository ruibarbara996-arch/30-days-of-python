# 18 Regular Expressions
from collections import Counter
import re

#1
paragraph = ("I love teaching. If you do not love teaching what else can you love. "
             "I love Python if you do not love something which can give you all the "
             "capabilities to develop an application what else can you love.")
words = re.findall(r"[A-Za-z]+", paragraph.lower())
print(Counter(words).most_common(1))

#2
import re
points = ['-12', '-4', '-3', '-1', '0', '4', '8']
positions = [int(re.search(r'-?\d+', p).group()) for p in points]
distance= max(positions)-min(positions)
print(distance)

##Level 2##
import re
def is_valid_variable(names):
    return re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',names) is not None

for n in ('first_name','first-name','1first_name','firstname'):
    print(n, is_valid_variable(n))

##Level 3##
import re
from collections import Counter

sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_sentence(text):
    return re.sub(r'[^A-Za-z\s]','',text)

def most_freq_words(text, n=3):
    ws= clean_sentence(text).lower().split()
    return Counter(ws).most_common(n)

print(clean_sentence(sentence))
print(most_freq_words(sentence))