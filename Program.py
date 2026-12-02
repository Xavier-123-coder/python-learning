from Finished_Results.Inputs.Finished_Input_loop_validation import collect_numbers

from Finished_Results.Algorithms.Sorting.Insertion_Sort.Finished_Insertion_Sort import insertion_sort

from Finished_Results.Algorithms.Binary_Search.Finished_Recursive_binary_search import find_number

numbers = collect_numbers()

if numbers is None:
    print("Exiting the program.")
else:
    numbers = insertion_sort(numbers)

    print(f"Here are your sorted numbers so far: {numbers}")
    
    def search():
        while True:
            try:
                target = int(input("Enter the number you want to find in your list: "))
                break
            except ValueError:
                print("Please enter a valid number.")

        result = find_number(numbers, target)

        if result == True:
            print(f"{target} was found in your list")
        else:
            print(f"{target} was not found in your list")

    search()

    while True:
        answer = input("Would you like to search again or Exit? ('Search'/'Exit'):\t").strip().capitalize()

        if answer == "Search":
            search()
        elif answer == "Exit":
            print("Exiting the program.")
            break
        else:
            print("Invalid input. Please enter 'Search' or 'Exit'.")
