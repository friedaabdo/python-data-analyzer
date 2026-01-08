
def analyze_numbers(numbers):
    if not numbers:
        return {total: 0, count: 0, average: 0, min: "None", max: "None"}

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
        print("2. Exit")
        choice = input("Please select an option (1 or 2): ")

        if choice == '1':
            collect_and_analyze()
        elif choice == '2':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
    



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

# print(__name__)

if __name__ == "__main__":
    main()