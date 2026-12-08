import csv

f=open("csvfile.csv","r")
reader=csv.DictReader(f)
for row in reader:
	print(row["name"],row["age"])
f.close()
