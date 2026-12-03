import csv

data = {
    "Name": ["Anu", "Rahul", "John"],
    "Age": [20, 21, 22],
    "City": ["Kochi", "Delhi", "Chennai"]
}


with open("student.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(data.keys())
    writer.writerows(zip(*data.values()))

print("Dictionary written to CSV file successfully!")


with open("student.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

