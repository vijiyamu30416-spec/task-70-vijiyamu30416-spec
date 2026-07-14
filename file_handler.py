import csv
import json

class FileHandler:

    def read_csv(self, filename):
        employees = []
        try:
            with open(filename, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    employees.append(row)
        except FileNotFoundError:
            print("CSV file not found!")
        return employees

    def read_json(self, filename):
        try:
            with open(filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            print("JSON file not found!")
            return {}