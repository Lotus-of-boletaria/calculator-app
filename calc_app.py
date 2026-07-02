# Ask user for 2 numbers and validate that they are numbers.
while True:
    try:
        num1 = float(input("Please enter a number (1 of 2): "))
        break
    except ValueError:
        print("That was not a number. Try again please: ")

while True:
    try:
        num2 = float(input("Please enter a number (2 of 2): "))
        break
    except ValueError:
        print("That was not a number. Try again please: ")

# Ask the user what kind of calculation they would like to do.
calculation_type = input("please enter the type pf calculation you want.\n"
                         "For addition, enter '+'\n"
                         "For subtraction, enter '-'\n"
                         "For multiplication enter'*'\n"
                         "For division enter '/': ")
while calculation_type != "+" and calculation_type != "-" and calculation_type != "*" and calculation_type != "/":
    calculation_type = input("That was not a valid input. Try again please: ")

# Calculte the answer based on user inputs.
if calculation_type == "+":
    calculation_answer = num1 + num2
elif calculation_type == "-":
    calculation_answer = num1 - num2
elif calculation_type == "*":
    calculation_answer = num1 * num2
elif calculation_type == "/":
    calculation_answer = num1 / num2

# Write the calculation and its answer to text file.
file = open("equations.txt", "a+")
file.write(f"{num1} {calculation_type} {num1} = {calculation_answer}\n")
file.close()

# Display the calculation and its answer to the user.
print(f"{num1} {calculation_type} {num1} = {calculation_answer}")

# Ask the user if they would like to print previous calculations.
print_request = input("Would you like to view previous"
                      "calculations?(Yes/No): ").lower()
while print_request != "yes" and print_request != "no":
    print_request = input("Please enter 'Yes' or 'No': ").lower()

# Either print the file or thank user for their time.
if print_request == "yes":
    file = None
    try:
        file = open('equations.txt', 'r')
        file_content = file.read()
        print("Previous calculations:")
        print(file_content)

    except FileNotFoundError:
        print("The file that you are trying to open does not exist")

    finally:
        if file is not None:
            file.close()

elif print_request == "no":
    print("Thank you for your time.")
