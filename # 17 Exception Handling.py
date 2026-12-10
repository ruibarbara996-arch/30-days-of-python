#17 Exception Handling

#1
names = ['Finland', 'Sweden', 'Norway','Denmark','Iceland', 'Estonia','Russia']
*nordic_countries, es, ru = names
print(*nordic_countries, es, ru)


##Example:

def safe_divide (a,b):
    try:
        return a/b
    except ZeroDivisionError:
        print('On this occasion you CANNOT divide by 0.')
        return None
    except TypeError:
        print('Please type an intenger (a number).')
        return None
    finally:
        pass

print(safe_divide(2,4),safe_divide(4,0),safe_divide('a',5))