import calendar as c

y=int(input("Enter the year:"))
if(c.isleap(y)):
	print(f"{y} is leap year.")
else:
	print(f"{y} is not leap year.")
