import csv

def baca_data():
    data = []
    try:
        with open("data.csv", mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
    except FileNotFoundError:
        pass
    return data