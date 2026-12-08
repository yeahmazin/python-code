import datetime as d
print("yesterday is:",d.date.today()-d.timedelta(days=1))
print("today is:",d.date.today())
print("tomorrow is:",d.date.today()+d.timedelta(days=1))

