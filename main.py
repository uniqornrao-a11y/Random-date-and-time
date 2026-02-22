#Write a program to generate a random date and time from the given start and end dates

import datetime
import random
start_year = int(input("Enter the start year: "))
end_year = int(input("Enter the end year: "))
year = random.randint(start_year, end_year)
month = random.randint(1,12)
if month == 4 or month == 9 or month == 6 or month == 11:
    day = random.randint(1,30)
elif month == 2:
    day = random.randint(1,28)
else:
    day = random.randint(1,31)
hour = random.randint(1,24)
minute = random.randint(1,60)
second = random.randint(1,60)

print(datetime.datetime(year,month,day,hour,minute,second))