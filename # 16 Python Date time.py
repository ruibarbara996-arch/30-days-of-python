# 16 Python Date time

#1
from datetime import datetime, date
now=datetime.now()
day= now.day
month=now.month
year=now.year
hour=now.hour
minute=now.minute
timestamp=now.timestamp()

print(day, month, year, hour, minute)
print('Current timestamp: ', timestamp)
print(f'{day}/{month}/{year}, {hour}:{minute}')

#2
t=now.strftime('%m/%d/%Y, %H:%M:%S')
print('Current time: ',t)

#3
date_string= '5 December, 2019'
print('The date string established is :', date_string)

#4
today = date( year=2026, month=11, day=26)
new_year = date( year=2027, month=1, day=1)
time_left_for_newyear= new_year - today
print('Time left for the end of the year is: ', time_left_for_newyear)

#5
date_string_2= date(1970,1,1)
difference=today-date_string_2
print('Between Jan 1st 1970 and today is: ', difference)

#6
# Uses of datetime: time-series analysis (prices indexed by date), timestamping
# application events/log lines, scheduling, computing ages/durations, showing
# post dates on a blog.
