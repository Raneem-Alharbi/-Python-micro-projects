import csv

numbers = []

with open("data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        numbers.append(int(row["Score"]))

print("Count:", len(numbers))
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))