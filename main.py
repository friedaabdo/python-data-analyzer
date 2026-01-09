from datetime import datetime
import json
from storage import save_numbers, load_numbers
from analyzer import analyze_numbers, print_analysis, save_report       

def collect_numbers():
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

    results = analyze_numbers(numbers)

    return results, numbers

def main():
    # initialize state
    numbers = []
    results = None

    # show menu options
    while True:
        print("Menu:")
        print("1. Enter numbers")
        print("2. Save numbers to JSON file")
        print("3. Load numbers from JSON file")
        print("4. Analyze current numbers")
        print("5. Save analysis report to file")
        print("6. Exit")
        choice = input("Please select an option (1, 2, 3, 4, 5, or 6): ")

        if choice == '1':
            results, numbers = collect_numbers()
            if results:
                print("Numbers have been entered")
            else:
                print("No numbers to analyze.")
        elif choice == '2':
            if numbers:
                save_numbers(numbers)
                print("Numbers saved to data.json")
            else:
                print("No numbers to save. Enter numbers first.")
        elif choice == '3':
            numbers = load_numbers()
            if numbers:
                print("Loading numbers from data.json...")
                print(numbers)
                
            else:
                print("No numbers loaded.")
        elif choice == '4':
            if numbers:
                results = analyze_numbers(numbers)
                print_analysis(results)
            else:
                print("No numbers to analyze. Enter or load numbers first.")
        elif choice == '5':
            if results:
                save_report(results)
                print("Report saved to report.txt")
            else:
                print("No analysis results to save. Run analysis first.")
        elif choice == '6':
            break
        else:
            print("Invalid choice. Please try again.")





if __name__ == "__main__":
    main()