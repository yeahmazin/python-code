import datetime
import time

n=datetime.datetime.now()
print("Current date and time:",n)
print("Current Year:",n.year)
print("Month of the year:",n.month)
print("Week number of the year:",n.isocalendar().week)
print("Weekday of the week:",n.strftime("%w"))
print("Day of year:",n.strftime("%j"))
print("Day of the month:",n.strftime("%d"))
print("Day of week:",n.strftime("%A"))
