import csv

with open('customers-100.csv', 'r') as file:
    csv_reader = csv.DictReader(file) # DictReader better than reader method because in dictreader we can access them using dictionary notation
    
    for line in csv_reader:
        print(line['First Name'], line['Last Name'])