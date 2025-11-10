import csv

with open("database.csv", encoding='utf-8-sig') as f:
    csvRead = csv.reader(f)
    for row in csvRead:
        print(row[1])  # Print only the age (second column)