import csv

data={'Name': ['Anu', 'Ammu', 'Manu'],'Age': [20, 21, 19],'Mark': [90, 85, 95]}

with open("csvfile.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(data.keys())
    writer.writerows(zip(*data.values()))

print("Data written successfully.")
with open("csvfile.csv","r") as f:
    reader=csv.reader(f)

    for row in reader:
        print(row)
