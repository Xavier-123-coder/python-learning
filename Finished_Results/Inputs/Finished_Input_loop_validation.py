def collect_numbers():
    
    numbers = []

    while True:

        choice = input("Type 'Start' to begin entering numbers or 'Exit' to quit:\t").strip().capitalize()

        if choice == "Start":
            break

        elif choice == "Exit":
            print("Exiting the program.")
            return None

        else:
            print("That isn't a choice. Please type 'Start' or 'Exit'.")

    def get():

        print("Type 'Stop' to stop entering numbers, when you want")

        while True:

            element = input("Enter a number:\t").strip().capitalize()

            if element == "Stop" and len(numbers) == 0:
                print("You must have entered at least one number first before you can stop entering them")
                continue
            elif element == "Stop":
                break
            else:
                try:
                    element = int(element)
                except ValueError:
                    print("That isn't an option. Please enter 'Stop' or an number")
                    continue
            
            numbers.append(element)

    get()

    return numbers
    
list = collect_numbers()

if list is None:
    print("Program cancelled.")
else:
    print(list)