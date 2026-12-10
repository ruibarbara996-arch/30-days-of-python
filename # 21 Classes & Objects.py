# 21 Classes & Objects

#1

import math
from collections import Counter

class Statistics:
    def __init__(self, data):
        self.data=data

    def count(self):
        return len(self.data)
    
    def sum(self):
        return sum(self.data)

    def max(self):
        return max(self.data)

    def min(self):
        return min(self.data)

    def range(self):
        return max(self.data)-min(self.data)

    def mean(self):
        return self.sum()/self.count()

    def median(self):
        s = sorted(self.data)
        mid = len(s)//2
        return s[mid] if len(s)%2 else (s[mid-1] + s[mid])/2

    def mode(self): #preciso de rever
        value, times = Counter(self.data).most_common(1)[0]
        return (value, times)

    def var(self):
        m = self.mean()
        return sum((x-m)**2 for x in self.data)/ self.count()

    def std(self):
        return math.sqrt(self.var())

    def freq_dist(self): 
        total=self.count()
        counts= Counter(self.data)
        return sorted(((round(c/total*100,1), v) for v,c in counts.items()), reverse=True)

    def describe (self):
        print('Count: ', self.count())
        print('Sum: ', self.sum())
        print('Min: ', self.min())
        print('Máx: ', self.max())
        print('Mean: ', round(self.mean(), 1))
        print('Range: ', self.range())
        print('Median: ', self.median())
        print('Mode: ', self.mode())
        print('Variance: ', round(self.var(),1))
        print('Standard Variance: ', round(self.std(),1))
        print('Frequency: ', self.freq_dist())

ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]

data= Statistics(ages)
data.describe()


#2

class PersonAccount:
    def __init__(self, firstname, lastname):
        self.firstname=firstname
        self.lastname=lastname
        self.incomes=[]
        self.expenses=[]

    def add_incomes(self, amount, description):
        self.incomes.append({'amount': amount, 'description':description})

    def add_expense(self, amount, description):
        self.expenses.append({'amount':amount, 'description':description})

    def total_income(self):
        return sum(i['amount'] for i in self.incomes)

    def total_expenses(self):
        return sum(e['amount'] for e in self.expenses)

    def account_balance(self):
        return self.total_income()-self.total_expenses()

    def account_info(self):
        return (f'{self.firstname} {self.lastname}\n'
                f'Income: {self.total_income():,.2}\n'
                f'Expenses: {self.total_expenses():,.2}\n'
                f'Balance: {self.account_balance():,.2}'
        )

acc = PersonAccount ('Rui', 'Bárbara Macedo')
acc.add_incomes(2500, 'Consulting retainer')
acc.add_incomes(300, 'Dividend')
acc.add_expense(800, 'Rent')
acc.add_expense(150, 'Groceries')
print(acc.account_info())