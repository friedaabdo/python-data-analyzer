def main():
    # ask the user how many numbers they would like to enter
    # loop to get that many numbers from the user
    # validate that each input is a number
    # strore numbers in a list
    # print the list of numbers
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
    numbers = []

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


# print(__name__)

if __name__ == "__main__":
    main()