import csv

data = {"Name": "Anu", "Age": 21}

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    for key, value in data.items():
        writer.writerow([key, value])

with open("data.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
