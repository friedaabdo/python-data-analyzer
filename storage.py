# create a function save_numbers (numbers, filename="data.json"):
# it should save the list of numbers to a json files as a dictionary with key "numbers"
# use indent =2
# overwrite the file if it already exists
# do not print anything in this function

import json

def save_numbers(numbers, filename="data.json"):
    with open(filename, "w") as f:
        json.dump({"numbers": numbers}, f, indent=2)

# Create a function load_numbers(filename="data.json")
# It should load the JSON file and return the list under the "numbers" key
# If the file does not exist, return an empty list
# Do not print anything in this function

def load_numbers(filename="data.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return data.get("numbers", [])
    except FileNotFoundError:
        return []