from datetime import datetime
import json
from storage import save_numbers, load_numbers


def analyze_numbers(numbers):
    if not numbers:
        return {"total": 0, "count": 0, "average": 0, "min": "None", "max": "None"}

    total = sum(numbers)
    count = len(numbers)
    average = total / count
    minimum = min(numbers)
    maximum = max(numbers)

    return {
        "total": total,
        "count": count,
        "average": average,
        "min": minimum,
        "max": maximum
    }



def main():
    #show menu options
    #1 enter numbers and analyze
    #2 exit

    while True:
        print("Menu:")
        print("1. Enter numbers and analyze")
        print("2. Save numbers to JSON file")
        print("3. Load numbers from JSON file")
        print("4. Exit")
        choice = input("Please select an option (1, 2, 3, or 4): ")

        if choice == '1':
            results, numbers = collect_and_analyze()
            if results:
                print("\nAnalysis Results:")
                print(f"Total: {results['total']}")
                print(f"Count: {results['count']}")
                print(f"Average: {results['average']}")
                print(f"Minimum: {results['min']}")
                print(f"Maximum: {results['max']}")
                
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open("report.txt", "w") as f:
                    f.write(f"Analysis Report - {timestamp}\n")
                    f.write("----------------------------\n")
                    f.write(f"Total: {results['total']}\n")
                    f.write(f"Count: {results['count']}\n")
                    f.write(f"Average: {results['average']}\n")
                    f.write(f"Minimum: {results['min']}\n")
                    f.write(f"Maximum: {results['max']}\n")
                print("Report saved to report.txt")
            else:
                print("No numbers to analyze.")
        elif choice == '2':
            save_numbers(numbers)
            print("Numbers saved to data.json")
        elif choice == '3':
            numbers = load_numbers()
            print("Loading numbers from data.json...")
            print(numbers)
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

    #save the analysis of the report to a file name report.txt
    # include a timestaamp in the report
    # overwrite the file each time the report is generated
    # do not create a new function
    



def collect_and_analyze():
    numbers = []
    count = input("Enter how many numbers would you like to enter?: ")
    while True:
        try:
            count = int(count)
            if count <= 0:
                print("Please enter a positive number.")
                count = input("Enter how many numbers would you like to enter?: ")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            count = input("Enter how many numbers would you like to enter?: ")
    print(count)


    for i in range(int(count)):
        while True:
            num = input(f"Enter number {i + 1}: ")
            try:
                number = float(num)
                numbers.append(number)
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    print("You entered the following numbers:")
    for number in numbers:
        if number.is_integer():
            print(int(number))
        else:
            print(number)
            #change for a commit comment

    results = analyze_numbers(numbers)
    if results:
        print("\nAnalysis Results:")
        print(f"Total: {results['total']}")
        print(f"Count: {results['count']}")
        print(f"Average: {results['average']}")
        print(f"Minimum: {results['min']}")
        print(f"Maximum: {results['max']}")
    else:
        print("No numbers to analyze.")

    return results, numbers

# print(__name__)

if __name__ == "__main__":
    main()