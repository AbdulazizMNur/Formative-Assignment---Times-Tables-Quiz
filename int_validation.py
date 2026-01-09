def ask_int(prompt):
    user_input = input(prompt)

    while user_input.isdigit() == False:
        print("Invalid Entry - Please enter a valid number")
        user_input = input(prompt)

    number = int(user_input)
    return number