
import csv

with open("contacts.csv", "r") as file:
    reader = csv.DictReader(file)

    for contact in reader:
        if contact["Name"].startswith("K"):
            print(contact["Name"], contact["Phone"])
